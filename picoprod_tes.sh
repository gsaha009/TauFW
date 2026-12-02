#!/bin/bash

usage() {
    printf 'Usage: %s {submit|resubmit|status} [--send]\n' "$0" >&2
    exit 2
}

action=${1-}
case "$action" in
    submit|resubmit|status) ;;
    *) usage ;;
esac
shift

send=false
if [[ ${1-} == --send ]]; then
    send=true
    shift
fi
(( $# == 0 )) || usage

for ((i = 950; i <= 1050; i += 5)); do
#for ((i = 1025; i <= 1050; i += 5)); do
    (( i == 1000 )) && continue
    printf -v value '%d.%03d' "$((i / 1000))" "$((i % 1000))"

    cmd=(pico.py "$action" -y 2022_postEE -c mutau -t "v22p23_TES${value/./p}" -s DY -E "'tes=$value'")

    printf '%s\n' "${cmd[*]}"
    if "$send"; then
        "${cmd[@]}"
    fi
done
