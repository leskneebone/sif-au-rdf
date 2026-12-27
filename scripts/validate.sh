#!/bin/sh
set -eu
echo "9abe03b755d66446b751dc5e38884db6e47af83ee415fab17ecb4ba8ab302ec9  sources/vocpub-5.1.ttl" | shasum -a 256 -c -
for f in generated/*.ttl provenance/*.ttl; do
    rapper -i turtle -c "$f"
done
for f in generated/*.ttl; do
    kurra shacl validate "$f" -s sources/vocpub-5.1.ttl -r summary
done
python scripts/validate.py
