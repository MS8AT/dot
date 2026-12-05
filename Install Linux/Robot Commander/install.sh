#!/usr/bin/env bash
# Remote Desktop Commander installer/launcher for glibc Linux x86_64 / ARM64.
# Run as your regular user: bash install.sh
# Upstream: https://desktopcommander.app/help/devices/connect-computer
# Installs a private Node.js 24 runtime only if the existing runtime is unsuitable.
# No sudo, system service, profile edits, or automatic device authorization.
set -euo pipefail

die() { printf 'Error: %s\n' "$*" >&2; exit 1; }

[[ "$(uname -s)" == Linux ]] || die 'Linux only.'
[[ "$EUID" -ne 0 ]] || die 'Run as a regular Linux user, not root.'
for cmd in curl tar sha256sum awk mktemp; do
  command -v "$cmd" >/dev/null 2>&1 || die "Missing prerequisite: $cmd"
done

node_ok() {
  command -v node >/dev/null 2>&1 &&
  command -v npx >/dev/null 2>&1 &&
  node -e 'const [major,minor]=process.versions.node.split(".").map(Number); process.exit((major>22 || (major===22 && minor>=12)) && typeof WebSocket==="function" ? 0 : 1)' >/dev/null 2>&1
}

runtime="$HOME/.local/share/robot-commander/node24"
if ! node_ok; then
  if [[ -x "$runtime/bin/node" ]]; then
    export PATH="$runtime/bin:$PATH"
  fi
fi

if ! node_ok; then
  case "$(uname -m)" in
    x86_64) arch=x64 ;;
    aarch64|arm64) arch=arm64 ;;
    *) die 'Automatic installation supports x86_64 and ARM64 only.' ;;
  esac
  [[ ! -e "$runtime" ]] || die "Existing runtime is unusable: $runtime. Inspect it before replacing it."
  printf 'Install a private Node.js 24 runtime in %s? [y/N] ' "$runtime"
  read -r answer </dev/tty || die 'Interactive terminal required.'
  case "$answer" in y|Y|yes|YES|Yes) ;; *) die 'Installation cancelled.' ;; esac

  mkdir -p "$(dirname "$runtime")"
  tmp="$(mktemp -d "$(dirname "$runtime")/.install.XXXXXXXX")"
  trap 'rm -rf -- "$tmp"' EXIT
  base='https://nodejs.org/dist'
  curl -fLSs --retry 2 "$base/latest-v24.x/SHASUMS256.txt" -o "$tmp/SHASUMS256.txt"
  archive="$(awk -v a="$arch" '$2 ~ ("^node-v24\\.[0-9]+\\.[0-9]+-linux-" a "\\.tar\\.gz$") {print $2}' "$tmp/SHASUMS256.txt")"
  [[ "$archive" =~ ^node-v24\.[0-9]+\.[0-9]+-linux-(x64|arm64)\.tar\.gz$ ]] || die 'Unable to select a unique Node.js archive.'
  version="${archive%%-linux-*}"
  version="${version#node-}"
  curl -fLSs --retry 2 "$base/$version/$archive" -o "$tmp/$archive"
  awk -v file="$archive" '$2==file' "$tmp/SHASUMS256.txt" > "$tmp/checksum"
  (cd "$tmp" && sha256sum --strict -c checksum)
  mkdir "$tmp/runtime"
  tar -xzf "$tmp/$archive" --strip-components=1 -C "$tmp/runtime"
  "$tmp/runtime/bin/node" -e 'if(typeof WebSocket!=="function") process.exit(1)' || die 'Downloaded Node.js cannot run on this system.'
  mv -T -- "$tmp/runtime" "$runtime"
  export PATH="$runtime/bin:$PATH"
  node_ok || die 'The new Node.js runtime is not usable.'
  rm -rf -- "$tmp"
  trap - EXIT
fi

printf 'Node.js: %s (%s)\n' "$(node -v)" "$(command -v node)"
printf 'Verify the device in your browser only if the codes match.\n'
printf 'Keep the terminal open; Ctrl+C disconnects this computer.\n'
exec npx --yes @wonderwhy-er/desktop-commander@latest remote
