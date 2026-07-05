# podkop-ctl

CLI utility for managing podkop proxy subscriptions, offline mirrors, and health monitoring.

## Commands

### import-sub
Download and import a proxy subscription into podkop UCI config.

```sh
podkop-ctl import-sub https://example.com/sub
podkop-ctl import-sub https://example.com/sub --proto vless hy2 --limit 10
podkop-ctl import-sub https://example.com/sub --dry-run
```

Supports vless, vmess, ss (shadowsocks), trojan, hy2/hysteria2.

### test-proxies
Query sing-box Clash API for proxy latency.

```sh
podkop-ctl test-proxies
podkop-ctl test-proxies --json
```

### notify
Telegram bot notifications.

```sh
podkop-ctl notify setup
podkop-ctl notify test
podkop-ctl notify check
```

### mirror
Download podkop packages for offline installation (useful when GitHub/openwrt feeds are blocked).

```sh
podkop-ctl mirror
podkop-ctl mirror --dir /mnt/usb/pkgs --force
```

Then install with: `opkg install /tmp/podkop-mirror/*.ipk`

### autoupdate
Schedule automatic subscription refresh via cron.

```sh
podkop-ctl autoupdate enable --url https://example.com/sub --interval 6
podkop-ctl autoupdate status
podkop-ctl autoupdate disable
```

### backup / restore
Export and import podkop UCI config.

```sh
podkop-ctl backup /tmp/podkop.conf
podkop-ctl restore /tmp/podkop.conf
```

### healthcheck
Check connectivity through the proxy, send Telegram alert on failure.

```sh
podkop-ctl healthcheck
podkop-ctl healthcheck --url https://google.com --retries 5
```
