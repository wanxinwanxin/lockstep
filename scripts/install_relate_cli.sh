#!/bin/sh
# The relate CLI, pinned to v1.5.0, the release Lockstep is built and tested with: Relate's own installer
# (relatedb.ai/install.sh) always takes the newest release and has no version option. This one downloads the v1.5.0
# binary for this machine from the GitHub release and installs it only if its sha256 matches the release's own
# manifest, kept next to this script (scripts/relate-v1.5.0.SHA256SUMS).
#
#   sh scripts/install_relate_cli.sh            # to ~/.local/bin/relate (RELATE_INSTALL_DIR to change it)
set -eu
VERSION=v1.5.0
here=$(cd "$(dirname "$0")" && pwd)
sums="$here/relate-$VERSION.SHA256SUMS"
case "$(uname -s)" in
Linux) os=linux ;;
Darwin) os=darwin ;;
*) echo "install_relate_cli.sh: Linux or macOS only; on Windows download relate-windows-amd64.exe from" \
        "https://github.com/relatedb/relate/releases/tag/$VERSION and check it against $sums" >&2; exit 1 ;;
esac
case "$(uname -m)" in
x86_64 | amd64) arch=amd64 ;;
aarch64 | arm64) arch=arm64 ;;
*) echo "install_relate_cli.sh: no relate $VERSION build for $(uname -m)" >&2; exit 1 ;;
esac
asset="relate-$os-$arch"
want=$(awk -v a="$asset" '$2 == a {print $1}' "$sums")
[ -n "$want" ] || { echo "install_relate_cli.sh: $asset isn't in $sums" >&2; exit 1; }
dir=${RELATE_INSTALL_DIR:-$HOME/.local/bin}
mkdir -p "$dir"
tmp=$(mktemp "$dir/.relate.XXXXXX")
trap 'rm -f "$tmp"' EXIT
curl --proto '=https' -sSfL -o "$tmp" "https://github.com/relatedb/relate/releases/download/$VERSION/$asset"
got=$( (command -v sha256sum >/dev/null && sha256sum "$tmp" || shasum -a 256 "$tmp") | awk '{print $1}')
if [ "$got" != "$want" ]; then
	echo "install_relate_cli.sh: $asset's sha256 is $got, not the release's $want; installing nothing" >&2
	exit 1
fi
chmod 755 "$tmp"
mv "$tmp" "$dir/relate"
trap - EXIT
echo "Installed relate $VERSION ($asset, sha256 checked) at $dir/relate"
case ":$PATH:" in *":$dir:"*) ;; *) echo "Note: $dir is not on your PATH" ;; esac
