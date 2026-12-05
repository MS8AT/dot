#!/usr/bin/env bash
# DOT Robot Commander root autostart. Debian/Ubuntu with systemd.
# WARNING: this is persistent remote administrative access, not a limited user session.
# Stop at any time: systemctl disable --now dot-robot-commander.service
set -euo pipefail
umask 077
die() { printf 'Error: %s\n' "$*" >&2; exit 1; }
[[ "$(uname -s)" == Linux && "$EUID" == 0 ]] || die 'Run in your root Linux terminal.'
[[ -d /run/systemd/system ]] || die 'A running systemd system manager is required.'
export HOME=/root
export PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
unit=dot-robot-commander.service
file="/etc/systemd/system/$unit"
marker='# DOT Robot Commander root service v1'

if systemctl is-active --quiet "$unit"; then
  printf 'Already running.\n'
  systemctl status "$unit" --no-pager
  exit 0
fi
if [[ -e "$file" || -L "$file" ]]; then
  [[ -f "$file" && ! -L "$file" ]] && grep -Fxq "$marker" "$file" || die 'An unrelated service file already exists.'
fi

printf 'Enable persistent Remote Desktop Commander with full root access? [y/N] '
read -r answer </dev/tty || die 'Interactive confirmation required.'
case "$answer" in y|Y|yes|YES|Yes) ;; *) die 'Cancelled.' ;; esac

node_ok() {
  command -v npm >/dev/null && command -v npx >/dev/null &&
  node -e 'const [major,minor]=process.versions.node.split(".").map(Number); process.exit((major>22 || (major===22 && minor>=12)) && typeof WebSocket==="function" ? 0 : 1)' >/dev/null 2>&1
}
if ! node_ok; then
  # Same NodeSource installation command used in the original instructions.
  command -v apt >/dev/null || die 'Install Node.js 22.12+ manually on this distribution.'
  curl -fsSL https://deb.nodesource.com/setup_22.x -o /tmp/nodesource_setup.sh &&
    bash /tmp/nodesource_setup.sh &&
    apt install -y nodejs
fi
node_ok || die 'Node.js >=22.12 with native WebSocket is required.'

if [[ ! -s "$HOME/.desktop-commander-device/device.json" ]]; then
  printf 'No saved authorization. First run:\n  npx -y @wonderwhy-er/desktop-commander@latest remote\n'
  printf 'Confirm the device in your browser, wait for it to connect, press Ctrl+C, then rerun this file.\n'
  exit 1
fi
if pgrep -u 0 -f '(^|/|[[:space:]])(desktop-commander|@wonderwhy-er/desktop-commander(@[^[:space:]]+)?)[[:space:]]+remote([[:space:]]|$)' >/dev/null; then
  die 'Commander is already running in another process. Stop the foreground session with Ctrl+C, then rerun.'
fi

npx_path="$(command -v npx)"
[[ "$npx_path" =~ ^/[a-zA-Z0-9_./-]+$ ]] || die 'Unexpected npx path.'
package='@wonderwhy-er/desktop-commander'
version="$(npm view "$package@latest" version)"
[[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || die 'Could not determine a stable package version.'
# Resolve the version once, instead of installing new code on each boot.
tmp="$(mktemp /etc/systemd/system/.dot-robot-commander.XXXXXXXX)"
trap 'rm -f -- "$tmp"' EXIT
cat > "$tmp" <<UNIT
$marker
[Unit]
Description=DOT Robot Commander (authorized root remote access)
Wants=network-online.target
After=network-online.target
ConditionPathExists=/root/.desktop-commander-device/device.json
StartLimitIntervalSec=600
StartLimitBurst=10

[Service]
Type=simple
User=root
Environment=HOME=/root
Environment=PATH=$PATH
WorkingDirectory=/root
ExecStart=$npx_path --yes $package@$version remote
Restart=always
RestartSec=30
TimeoutStopSec=30
UMask=0077

[Install]
WantedBy=multi-user.target
UNIT
chmod 644 "$tmp"
mv -f -- "$tmp" "$file"
systemctl daemon-reload
systemctl enable --now "$unit"
sleep 2
systemctl is-active --quiet "$unit" || die "Service not active; inspect journalctl -u $unit -n 50"
printf 'Service active. Verify your computer is online at https://mcp.desktopcommander.app/ before closing the terminal.\n'
printf 'Stop: systemctl disable --now %s\n' "$unit"
