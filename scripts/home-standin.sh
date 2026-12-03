#!/bin/sh
export PATH=/usr/bin:/usr/sbin:/bin:/sbin:$PATH
L=/media/developer/launcher-home-prep
LOG=/tmp/launcher-home-standin.log
log() { echo "$(date) home-standin[$$]: $*" >> "$LOG" 2>/dev/null; }
show() {
  for f in "$L/wam-launch.json" "$L/wam-launch.json.str"; do
    [ -f "$f" ] || continue
    r=$(/usr/bin/luna-send -n 1 -w 8000 \
      'luna://com.palm.webappmanager/launchApp' \
      "$(cat "$f")" </dev/null 2>&1 | tr -d '\n')
    case "$r" in
      *'"returnValue":true'*|*'"returnValue": true'*)
        log "Launcher accepted ($1)"; return 0 ;;
      *) log "Launch failed ($1): $(echo "$r" | cut -c1-200)" ;;
    esac
  done
  return 1
}
log "Stand-in started"
show start
for m in registerApp registerNativeApp; do
  /usr/bin/luna-send -i -a com.webos.app.home \
    "luna://com.webos.applicationManager/$m" '{}' </dev/null 2>&1 |
  while IFS= read -r line; do
    case "$line" in
      *'"event"'*relaunch*) show relaunch ;;
      *'"event"'*close*) log "Close event"; exit 0 ;;
      *'"returnValue"'*false*) log "Registration rejected: $m" ;;
      *'"returnValue"'*true*) log "Registration response: $m" ;;
    esac
  done
  log "$m ended"
done
while :; do sleep 60; done
