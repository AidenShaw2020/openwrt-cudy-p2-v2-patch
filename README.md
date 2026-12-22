# Cudy P2 v2 OpenWrt patch

Custom OpenWrt patch for Cudy P2 v2 with MeiG SRM810-EU / SPRD PCIe modem support.

Tested baseline:

- OpenWrt 25.12.5

Patch file:

- `patches/cudy-p2-openwrt-25.12.5.patch`

This patch is based on work from:

- https://github.com/zekica/openwrt-sprd-pcie
- https://github.com/openwrt/openwrt/pull/23721

## Apply
```sh
git clone https://git.openwrt.org/openwrt/openwrt.git openwrt-p2-v2
git clone https://github.com/AidenShaw2020/openwrt-cudy-p2-v2-patch.git openwrt-cudy-p2-v2-patch
cd openwrt-p2-v2
git checkout v25.12.5
git am ../openwrt-cudy-p2-v2-patch/patches/cudy-p2-openwrt-25.12.5.patch
cp ../openwrt-cudy-p2-v2-patch/records/r2/feeds.buildinfo feeds.conf
./scripts/feeds update -a
./scripts/feeds install -a
cp ../openwrt-cudy-p2-v2-patch/records/r2/config.buildinfo .config
install -d files/usr/share/doc/cudy-p2-v2
install -m 0644 ../openwrt-cudy-p2-v2-patch/notices/cudy-p2-v2/* files/usr/share/doc/cudy-p2-v2/
make defconfig
make -j$(nproc) V=s
```

## Firmware notices

The overlay above installs [license texts and a seven-file firmware inventory](notices/cudy-p2-v2/)
into the root filesystem. Keep them with the firmware. Compare against an
unpacked root filesystem from its root directory using
`sha256sum -c usr/share/doc/cudy-p2-v2/SHA256SUMS`. If files differ, check
the actual versions and update the notices before distributing any image.
Adding the notices changes the resulting image digest. The historical
checksums under records are for the original downloads only.

## Release records

After building, run `python3 ../openwrt-cudy-p2-v2-patch/capture_build.py bin/targets/TARGET/SUBTARGET` with the actual output directory. Review build-record.zip for credentials and private feed URLs before sharing. Freeze feed commits from revisions.txt when rebuilding. Keep the complete source trees, package downloads, local changes, scripts and license notices alongside the matching binaries. The record is metadata only. It cannot reconstruct previous releases.

## Modem driver sources

[Driver hashes](records/sprd-pcie.tsv) compare all 60 files under `package/kernel/sprd-pcie` after applying each historical patch with `git am` to OpenWrt v25.12.5. Paths omit the leading `package/`. Hash the committed bytes with `git show HEAD:package/kernel/sprd-pcie/src/sipa/sipa_debugfs.c | sha256sum` for example.

- Upstream is [zekica at baf6771](https://github.com/zekica/openwrt-sprd-pcie/tree/baf67713fa782a3adff2afe7b75493114b8760cc). The [standalone fork](https://github.com/AidenShaw2020/openwrt-sprd-pcie/tree/1300c9f6ce30a4a8829ab6803a34b2e8e43ff560) is a separate comparison point.
- [r1](https://github.com/AidenShaw2020/openwrt-cudy-p2-v2-patch/tree/99690ed95c2edf0e0becedb6059906c43bdfce7e) matches upstream in 45 files. [r2](https://github.com/AidenShaw2020/openwrt-cudy-p2-v2-patch/tree/5b4366ee8ea326db6a9fa98bb1d20ff3fb61e605) matches in 43. Counts include whitespace differences as changes.
- Both patches match the standalone fork for `modem_ctrl.c` and `sipa_debugfs.c`. The two Cudy versions match each other in 53 files. Retain the exact versioned patch for each build. These comparisons do not prove a complete module rebuild or license coverage for unmarked files.

## Historical releases

Binary downloads are paused. Build locally using the instructions above. For each
historical version use the patch from the matching tag. Verify the patch digest
from the repository root before applying it.

- [First version](records/r1/) — the sysupgrade package database identifies
  151 packages. This reconstruction has no original manifest checksum.
  The original feed revisions are unconfirmed.
- [Second version](records/r2/) — 177 packages. The reconstructed manifest
  and the [OpenWrt 25.12.5 metadata](https://downloads.openwrt.org/releases/25.12.5/targets/mediatek/filogic/)
  for feeds and version match the original SHA-256 values. The three device selection lines in config.buildinfo match the original
  SHA-256 as well. This reduced configuration relies on the patched device
  defaults and does not replace a full source archive.

Both sysupgrade images identify OpenWrt r33051-f5dae5ece4. The TSV files list
package names, versions, declared licenses and origins from lib/apk/db/installed.
The same four fields in each initramfs match its sysupgrade counterpart.
Blank fields reflect the original package metadata. For eip197-mini-firmware,
mt7981-wo-firmware and kmod-sprd-pcie see [additional evidence](notices/cudy-p2-v2/ORIGIN.txt).
This comparison does not establish a complete source match or permission
to redistribute all components.
