include $(TOPDIR)/rules.mk

PKG_NAME:=podkop-ctl
PKG_VERSION:=0.1.0
PKG_RELEASE:=1

PKG_MAINTAINER:=bossfight33r <bossfighter@proton.me>
PKG_LICENSE:=GPL-2.0-or-later

include $(INCLUDE_DIR)/package.mk

define Package/podkop-ctl
	SECTION:=net
	CATEGORY:=Network
	DEPENDS:=+podkop +python3-light +python3-urllib
	TITLE:=CLI tools for podkop subscription management
	URL:=https://github.com/bossfight33r/podkop
	PKGARCH:=all
endef

define Package/podkop-ctl/description
	Command-line utility for managing podkop proxy subscriptions.
	Supports subscription import, proxy latency testing, offline
	package mirroring, automatic updates via cron, and Telegram notifications.
endef

define Build/Configure
endef

define Build/Compile
endef

define Package/podkop-ctl/install
	$(INSTALL_DIR) $(1)/usr/bin
	$(INSTALL_BIN) ./files/podkop-ctl $(1)/usr/bin/podkop-ctl
endef

$(eval $(call BuildPackage,podkop-ctl))
