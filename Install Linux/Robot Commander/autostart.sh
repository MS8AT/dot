#!/usr/bin/env bash
# DOT Robot Commander autostart v1 — Linux/systemd, regular user only.
# Installs a user service for an already authorized Remote Desktop Commander.
# This is a DOT helper, not an official upstream systemd installer.
set -euo pipefail
umask 077

die() { printf 'Error: %s\n' "$*" >&2; exit 1; }
[[ "$(uname -s)" == Linux ]] || die 'Linux only.'
[[ "$EUID" -ne 0 ]] || die 'Run as the regular user who authorized this device, not root.'
for cmd in systemctl loginctl npm npx node; do
  if [[ "$cmd" == systemctl || "$cmd" == loginctl ]]; then
    command -v "$cmd" >/dev/null 2>&1 || die "Missing prerequisite: $cmd"
  fi
done
systemctl --user show-environment >/dev/null 2>&1 || die 'No active systemd user manager. Run from your normal logged-in session.'

node_ok() {
  command -v node >/dev/null 2>&1 &&
  command -v npm >/dev/null 2>&1 &&
  command -v npx >/dev/null 2>&1 &&
  node -e 'const [major,minor]=process.versions.node.split(".").map(Number); process.exit((major>22 || (major===22 && minor>=12)) && typeof WebSocket==="function" ? 0 : 1)' >/dev/null 2>&1
}
data="$HOME/.local/share/robot-commander"
if ! node_ok; then
  export PATH="$data/node24/bin:$PATH"
fi
node_ok || die 'Node.js >=22.12 with WebSocket is required. Run the DOT install.sh first.'
session="$HOME/.desktop-commander-device/device.json"
[[ -s "$session" && -r "$session" ]] || die 'No saved device session for this user. Run install.sh, authorize in the browser, wait until connected, stop with Ctrl+C, and retry.'

unit=dot-robot-commander.service
unit_dir="$HOME/.config/systemd/user"
unit_file="$unit_dir/$unit"
launcher="$data/autostart-launch.sh"
marker='# DOT Robot Commander autostart v1'
if systemctl --user is-active --quiet "$unit"; then
  printf 'Service already running. Linger: %s\n' "$(loginctl show-user "$(id -u)" -p Linger --value 2>/dev/null || true)"
  printf 'Stop: systemctl --user disable --now %s\n' "$unit"
  exit 0
fi
for file in "$unit_file" "$launcher"; do
  if [[ -e "$file" || -L "$file" ]]; then
    [[ -f "$file" && ! -L "$file" ]] && grep -Fxq "$marker" "$file" || die "Refusing to overwrite an unrelated file: $file"
  fi
done

printf '\nThis will keep authorized remote file and terminal access available as your user.\n'
printf 'Stop any foreground Remote Desktop Commander process with Ctrl+C first.\n'
printf 'Install and enable the persistent user service? [y/N] '
read -r answer </dev/tty || die 'Interactive terminal required.'
case "$answer" in y|Y|yes|YES|Yes) ;; *) die 'Cancelled.' ;; esac

node_bin="$(dirname "$(type -P node)")"
npx_path="$(type -P npx)"
npx_bin="$(dirname "$npx_path")"
export PATH="$node_bin:$npx_bin:$PATH"
package='@wonderwhy-er/desktop-commander'
version="$(npm view "$package@latest" version)"
[[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || die 'Could not resolve a stable npm version.'
printf 'Preparing Commander version %s\n' "$version"
# Download through npm now; the installed service uses the same pinned version.
"$npx_path" --yes "$package@$version" remote --help >/dev/null

mkdir -p "$unit_dir" "$data"
tmp_launch="$(mktemp "$data/.launch.XXXXXXXX")"
tmp_unit="$(mktemp "$unit_dir/.unit.XXXXXXXX")"
trap 'rm -f -- "$tmp_launch" "$tmp_unit"' EXIT
{
  printf '#!/usr/bin/env bash\n%s\n' "$marker"
  printf 'set -euo pipefail\numask 077\n'
  printf 'export PATH=%q:$PATH\n' "$node_bin:$npx_bin:/usr/local/bin:/usr/bin:/bin"
  printf 'exec %q --yes %q remote\n' "$npx_path" "$package@$version"
} > "$tmp_launch"
chmod 700 "$tmp_launch"
cat > "$tmp_unit" <<'UNIT'
# DOT Robot Commander autostart v1
[Unit]
Description=DOT Robot Commander (authorized remote access)
ConditionPathExists=%h/.desktop-commander-device/device.json
StartLimitIntervalSec=600
StartLimitBurst=10

[Service]
Type=simple
WorkingDirectory=%h
ExecStart=/bin/bash "%h/.local/share/robot-commander/autostart-launch.sh"
Restart=on-failure
RestartSec=30
TimeoutStopSec=30
UMask=0077

[Install]
WantedBy=default.target
UNIT
chmod 600 "$tmp_unit"
mv -f -- "$tmp_launch" "$launcher"
mv -f -- "$tmp_unit" "$unit_file"
systemctl --user daemon-reload
systemctl --user enable --now "$unit"
sleep 2
if ! systemctl --user is-active --quiet "$unit"; then
  printf 'Service did not stay active. Inspect: journalctl --user -u %s -n 50\n' "$unit" >&2
  exit 1
fi

if [[ "$(loginctl show-user "$(id -u)" -p Linger --value 2>/dev/null || true)" != yes ]]; then
  printf 'Also keep the service running after logout and start it at boot? [y/N] '
  read -r answer </dev/tty || answer=no
  case "$answer" in
    y|Y|yes|YES|Yes)
      if ! loginctl enable-linger "$(id -u)"; then
        printf 'Enable lingering manually: sudo loginctl enable-linger "$(id -un)"\n'
      fi
      ;;
    *) printf 'Lingering not enabled; boot without login is not guaranteed.\n' ;;
  esac
fi
printf '\nService: %s\n' "$(systemctl --user is-active "$unit")"
printf 'Linger: %s\n' "$(loginctl show-user "$(id -u)" -p Linger --value 2>/dev/null || true)"
printf 'Verify the device is online at https://mcp.desktopcommander.app/ before closing the terminal.\n'
printf 'Status: systemctl --user status %s\n' "$unit"
printf 'Stop and disable: systemctl --user disable --now %s\n' "$unit"
printf 'To reconnect an expired session, stop the service and authorize interactively as the same user.\n'
