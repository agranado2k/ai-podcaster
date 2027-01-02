#!/bin/sh
# The project's C2PA signing PKI (PRD-01 R10), made by the operator on their own machine.
# No agent and no CI job runs this: the CA key it makes never leaves the operator's keeping.
#
#   sh ops/signing-certificate.sh ca   <ca-dir>            # once: the offline CA
#   sh ops/signing-certificate.sh leaf <ca-dir> <out-dir>  # the episode signer, under that CA
#
# Both are EC P-256. The leaf has the profile the suite's throwaway signer has
# (tests/test_audio_finishing.py): CA:FALSE, digitalSignature, extendedKeyUsage
# emailProtection, subject and authority key identifiers. See ops/README.md for what to do
# with each file.
set -eu

umask 077
ORG="ai-podcaster"

usage() {
	echo "usage: sh ops/signing-certificate.sh ca <ca-dir> | leaf <ca-dir> <out-dir>" >&2
	exit 2
}

[ $# -ge 2 ] || usage
command="$1"
ca_dir="$2"

case "$command" in
ca)
	[ $# -eq 2 ] || usage
	[ ! -e "$ca_dir/ca.key" ] || { echo "refusing: $ca_dir/ca.key already exists" >&2; exit 1; }
	mkdir -p "$ca_dir"
	openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:P-256 \
		-keyout "$ca_dir/ca.key" -out "$ca_dir/ca.pem" -days 3650 -sha256 \
		-subj "/CN=ai-podcaster signing CA/O=$ORG" \
		-addext "basicConstraints=critical,CA:TRUE,pathlen:0" \
		-addext "keyUsage=critical,keyCertSign,cRLSign" \
		-addext "subjectKeyIdentifier=hash"
	echo "CA written: $ca_dir/ca.pem (public) and $ca_dir/ca.key (passphrase-protected, keep offline)"
	;;
leaf)
	[ $# -eq 3 ] || usage
	out_dir="$3"
	[ -f "$ca_dir/ca.key" ] && [ -f "$ca_dir/ca.pem" ] || { echo "no CA in $ca_dir" >&2; exit 1; }
	mkdir -p "$out_dir"
	work=$(mktemp -d)
	trap 'rm -rf "$work"' EXIT
	# The signing key is unencrypted PKCS#8, because CI reads it from an Actions secret.
	openssl req -new -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes \
		-keyout "$out_dir/signing.key" -out "$work/signing.csr" \
		-subj "/CN=ai-podcaster episode signer/O=$ORG"
	cat >"$work/signing.ext" <<-'EXT'
		basicConstraints=critical,CA:FALSE
		keyUsage=critical,digitalSignature
		extendedKeyUsage=emailProtection
		subjectKeyIdentifier=hash
		authorityKeyIdentifier=keyid
	EXT
	serial="0x$(openssl rand -hex 8)"
	openssl x509 -req -in "$work/signing.csr" -CA "$ca_dir/ca.pem" -CAkey "$ca_dir/ca.key" \
		-set_serial "$serial" -days 825 -sha256 -extfile "$work/signing.ext" \
		-out "$out_dir/signing.pem"
	openssl verify -CAfile "$ca_dir/ca.pem" "$out_dir/signing.pem"
	echo "signer written: $out_dir/signing.pem and $out_dir/signing.key (secret)"
	;;
*)
	usage
	;;
esac
