#!/bin/sh
# Capture the two sibling repositories from the project root.
set -eu
for repo in ../specgen_input_au ../sifxml2go; do
    git -C "$repo" remote get-url origin
    git -C "$repo" for-each-ref --format='%(refname:short) %(objectname) %(creatordate:short) %(subject)' refs/remotes/origin refs/tags
    git -C "$repo" ls-tree HEAD | awk '$1 == "160000"'
done
