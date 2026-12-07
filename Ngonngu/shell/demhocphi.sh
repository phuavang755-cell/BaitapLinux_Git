#!/bin/bash
script_dir="$(cd "$(dirname "$0")" && pwd)"
file="${1:-$script_dir/../../data/khoahoc.csv}"

count=0
while IFS=, read -r ma ten buoi hocphi; do
    hocphi="${hocphi%$'\r'}"
    [[ "$hocphi" =~ ^[0-9]+$ ]] || continue
    if (( hocphi > 1000000 )); then
        count=$((count + 1))
    fi
done < "$file"

echo "So khoa hoc co hoc phi > 1.000.000 VND: $count"
