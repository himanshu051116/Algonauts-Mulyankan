#!/usr/bin/env bash
set -euo pipefail

# This rehearsal creates synthetic data in an isolated, temporary PostgreSQL
# container. It takes no endpoints or application credentials.
image=${1:-postgres:16-alpine}
container="mulyankan-recovery-$(date +%s)-$$"
work=$(mktemp -d)
cleanup() {
    docker rm --force "$container" >/dev/null 2>&1 || true
    rm -f "$work/valid.dump" "$work/wrong-data.dump" "$work/truncated.dump" "$work/restore.log"
    rmdir "$work"
}
trap cleanup EXIT

docker image inspect "$image" >/dev/null
printf 'image_id,%s\n' "$(docker image inspect --format '{{.Id}}' "$image")"
docker run --detach --pull=never --name "$container" \
    --network none --memory 256m --cpus 0.5 --pids-limit 100 \
    --tmpfs /var/lib/postgresql/data:rw,size=96m \
    -e POSTGRES_HOST_AUTH_METHOD=trust "$image" -c listen_addresses= >/dev/null

for attempt in {1..30}; do
    if docker exec "$container" pg_isready -q -U postgres &&
        docker exec "$container" psql -XAt -U postgres -d postgres -c 'select 1' | grep -qx 1; then
        break
    fi
    sleep 1
done
docker exec -i "$container" psql -X -q -v ON_ERROR_STOP=1 -U postgres -d postgres <<'SQL'
CREATE DATABASE synthetic_source;
\connect synthetic_source
CREATE TABLE proposals (id integer PRIMARY KEY, title text NOT NULL);
CREATE TABLE evaluations (
    proposal_id integer NOT NULL REFERENCES proposals(id),
    criterion integer NOT NULL,
    outcome text NOT NULL,
    PRIMARY KEY (proposal_id, criterion)
);
INSERT INTO proposals VALUES (1, 'Synthetic recovery proposal'), (2, 'Second synthetic proposal');
INSERT INTO evaluations
SELECT p.id, criterion, CASE WHEN criterion % 3 = 0 THEN 'abstain' ELSE 'advisory' END
FROM proposals p CROSS JOIN generate_series(1, 23) AS rubric(criterion);
SQL
digest() {
    docker exec -i "$container" psql -XAqt -v ON_ERROR_STOP=1 -U postgres -d "$1" <<'SQL' | sha256sum | cut -d ' ' -f 1
SELECT id, title FROM proposals ORDER BY id;
SELECT proposal_id, criterion, outcome FROM evaluations ORDER BY proposal_id, criterion;
SQL
}
expected="$(digest synthetic_source)"
docker exec "$container" pg_dump -U postgres -Fc synthetic_source >"$work/valid.dump"
docker exec "$container" psql -Xq -v ON_ERROR_STOP=1 -U postgres -d synthetic_source \
    -c "UPDATE evaluations SET outcome = 'advisory' WHERE proposal_id = 1 AND criterion = 3"
docker exec "$container" pg_dump -U postgres -Fc synthetic_source >"$work/wrong-data.dump"
head -c -32 "$work/valid.dump" >"$work/truncated.dump"

printf 'run,case,expected,catalog_only,verified_restore,restore_verification_ms\n'
for run in 1 2 3; do
    for scenario in valid wrong-data truncated missing; do
        archive="$work/$scenario.dump"
        want=reject
        if [[ $scenario == valid ]]; then want=accept; fi
        catalog=reject
        if [[ -s $archive ]] &&
            docker exec -i "$container" pg_restore --list <"$archive" >/dev/null 2>&1; then
            catalog=accept
        fi
        result=reject
        elapsed=
        if [[ -s $archive ]]; then
            target="synthetic_restore"
            docker exec "$container" dropdb --if-exists -U postgres "$target" >/dev/null 2>&1
            docker exec "$container" createdb -U postgres "$target"
            started=$(date +%s%N)
            if docker exec -i "$container" pg_restore --exit-on-error -U postgres -d "$target" \
                <"$archive" >"$work/restore.log" 2>&1 &&
                [[ "$(digest "$target")" == "$expected" ]]; then
                result=accept
            fi
            elapsed=$(( ($(date +%s%N) - started) / 1000000 ))
        fi
        printf '%s,%s,%s,%s,%s,%s\n' "$run" "$scenario" "$want" "$catalog" "$result" "$elapsed"
        [[ $result == "$want" ]]
    done
done
