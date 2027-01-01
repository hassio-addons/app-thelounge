ARG BUILD_FROM=ghcr.io/hassio-addons/base:22.1.0
# hadolint ignore=DL3006
FROM ${BUILD_FROM}

# Copy The Lounge package.json, with its lock file and the npm settings
COPY package.json package-lock.json .npmrc /opt/

# Set workdir
WORKDIR /opt

# Set shell
SHELL ["/bin/bash", "-o", "pipefail", "-c"]

# Install packages
#
# The lock file decides what gets installed, and "npm audit signatures" fails
# the build when a registry signature or attestation does not check out. Install
# scripts have to be listed in "allowScripts" in package.json.
#
# The Lounge asks for its IRC library from Git, for which npm would install all
# development dependencies of that library, outside of our lock file. So it is
# overridden in package.json with the archive of the same commit. That is only
# for this version of The Lounge: check the commit when updating it.
#
# The other overrides there replace dependencies with known vulnerabilities that
# The Lounge pins. They are for this version only too. The one of "file-type" is
# missing on purpose: The Lounge can not find its uploads with a patched version.
#
# Themes are installed with a copy of Yarn that The Lounge brings along itself.
RUN \
    apk add --no-cache --virtual .build-dependencies \
        npm=12.2.3-r0 \
    \
    && apk add --no-cache \
        icu-data-full=78.3-r0 \
        nginx=1.30.9-r0 \
        nodejs=26.15.1-r0 \
    \
    && npm ci \
        --no-audit \
        --no-fund \
        --no-update-notifier \
        --omit=dev \
        --strict-allow-scripts \
    && npm audit signatures \
    && ln -s /opt/node_modules/.bin/thelounge /usr/local/bin/thelounge \
    \
    && npm cache clean --force \
    && apk del --no-cache --purge .build-dependencies \
    && rm -fr \
        /opt/.npmrc \
        /root/.npm \
        /tmp/*

# Copy root filesystem
COPY rootfs /

# Build arguments
ARG BUILD_ARCH
ARG BUILD_DATE
ARG BUILD_DESCRIPTION
ARG BUILD_NAME
ARG BUILD_REF
ARG BUILD_REPOSITORY
ARG BUILD_VERSION

# Labels
LABEL \
    io.hass.name="${BUILD_NAME}" \
    io.hass.description="${BUILD_DESCRIPTION}" \
    io.hass.arch="${BUILD_ARCH}" \
    io.hass.type="addon" \
    io.hass.version=${BUILD_VERSION} \
    maintainer="Timmo <contact@timmo.xyz>" \
    org.opencontainers.image.title="${BUILD_NAME}" \
    org.opencontainers.image.description="${BUILD_DESCRIPTION}" \
    org.opencontainers.image.vendor="Home Assistant Community Apps" \
    org.opencontainers.image.authors="Timmo <contact@timmo.xyz>" \
    org.opencontainers.image.licenses="MIT" \
    org.opencontainers.image.url="https://frenck.dev/home-assistant-apps" \
    org.opencontainers.image.source="https://github.com/${BUILD_REPOSITORY}" \
    org.opencontainers.image.documentation="https://github.com/${BUILD_REPOSITORY}/blob/main/README.md" \
    org.opencontainers.image.created=${BUILD_DATE} \
    org.opencontainers.image.revision=${BUILD_REF} \
    org.opencontainers.image.version=${BUILD_VERSION}
