#!/usr/bin/env bash
# DOT: Debian/Ubuntu update and Remote Desktop Commander installation.
# Run as a regular user with sudo. --allow-root is an explicit override.
set -Eeuo pipefail
umask 077
trap 'printf "ERROR: line %s; installation stopped.\n" "$LINENO" >&2' ERR

allow_root=0
case "${1:-}" in
  '') ;;
  --allow-root) allow_root=1 ;;
  *) echo "Usage: bash $0 [--allow-root]" >&2; exit 2 ;;
esac
if (( EUID == 0 && allow_root == 0 )); then
  echo 'Run as an ordinary Linux user with sudo. Root gives Commander full access.' >&2
  echo 'On a dedicated test server only, use --allow-root if intended.' >&2
  exit 1
fi
if (( EUID == 0 )); then
  admin=()
  echo 'WARNING: Commander will run with root privileges.' >&2
else
  command -v sudo >/dev/null || { echo 'sudo is required.' >&2; exit 1; }
  sudo -v
  admin=(sudo)
fi
command -v apt-get >/dev/null || { echo 'This script requires Debian/Ubuntu with APT.' >&2; exit 1; }
case "$(uname -m)" in
  x86_64) arch=x64 ;;
  aarch64|arm64) arch=arm64 ;;
  *) echo 'Supported architectures: x86_64 and ARM64.' >&2; exit 1 ;;
esac
printf '\n[1/4] Update Linux packages (services may restart).\n'
"${admin[@]}" apt-get update
"${admin[@]}" apt-get upgrade -y
"${admin[@]}" apt-get install -y ca-certificates curl tar gzip coreutils

base="${XDG_DATA_HOME:-$HOME/.local/share}/dot-commander"
mkdir -p -- "$base"
export PATH="$base/node24/bin:$PATH"
node_ok() {
  command -v node >/dev/null && command -v npm >/dev/null && command -v npx >/dev/null &&
    node -e 'const [a,b]=process.versions.node.split(".").map(Number); process.exit(a>22 || (a===22 && b>=12) ? 0:1)'
}
printf '\n[2/4] Check Node.js (minimum 22.12).\n'
if ! node_ok; then
  tmp=$(mktemp -d "$base/node-download.XXXXXX")
  trap 'rm -rf -- "$tmp"' EXIT
  curl --fail --silent --show-error --location --retry 3 --proto '=https' --proto-redir '=https' https://nodejs.org/dist/latest-v24.x/SHASUMS256.txt -o "$tmp/SHASUMS256.txt"
  archive=$(awk -v a="$arch" '$2 ~ ("^node-v24\\.[0-9]+\\.[0-9]+-linux-" a "\\.tar\\.gz$") {print $2}' "$tmp/SHASUMS256.txt")
  [[ "$archive" =~ ^node-v24\.[0-9]+\.[0-9]+-linux-(x64|arm64)\.tar\.gz$ ]] || { echo 'No unique matching Node archive.' >&2; exit 1; }
  version=${archive#node-}; version=${version%-linux-*}
  curl --fail --silent --show-error --location --retry 3 --proto '=https' --proto-redir '=https' "https://nodejs.org/dist/$version/$archive" -o "$tmp/$archive"
  awk -v a="$archive" '$2==a {print}' "$tmp/SHASUMS256.txt" > "$tmp/checksum.txt"
  (cd "$tmp" && sha256sum -c checksum.txt)
  mkdir "$tmp/runtime"
  tar -xzf "$tmp/$archive" --strip-components=1 -C "$tmp/runtime"
  "$tmp/runtime/bin/node" --version
  if [[ -e "$base/node24" || -L "$base/node24" ]]; then
    backup=$(mktemp -d "$base/node-backup.XXXXXX")
    mv -- "$base/node24" "$backup/runtime"
    printf 'Previous private Node runtime saved in %s\n' "$backup"
  fi
  mv -- "$tmp/runtime" "$base/node24"
  rm -rf -- "$tmp"
  trap - EXIT
  hash -r
fi
node_ok || { echo 'Node/npm requirements not met.' >&2; exit 1; }
node --version
npm --version

printf '\n[3/4] Install or update Commander in a dedicated prefix.\n'
pkg='@wonderwhy-er/desktop-commander'
app="$base/app"
mkdir -p -- "$app"
# Reinstall only the package maintained by this script, not other MCP servers.
if [[ -f "$app/node_modules/$pkg/package.json" ]]; then
  npm uninstall --prefix "$app" --no-audit --no-fund "$pkg"
fi
npm install --prefix "$app" --no-audit --no-fund "$pkg@latest"
node -p 'require(process.argv[1]).version' "$app/node_modules/$pkg/package.json"

printf '\n[4/4] Start Remote Desktop Commander.\n'
printf 'If already running in another terminal, stop that old session with Ctrl+C first.\n'
printf 'Verify the matching device code in the browser. Keep this terminal open.\n'
printf 'No automatic reboot or logout is performed.\n'
if [[ -f /var/run/reboot-required ]]; then
  echo 'Linux reports a reboot is needed; plan it separately.'
fi
exec "$app/node_modules/.bin/desktop-commander" remote
