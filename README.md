[![en](https://img.shields.io/badge/lang-en-blue.svg)](README.md)
[![ru](https://img.shields.io/badge/lang-ru-green.svg)](README.ru.md)

# AXIS M3006-V board and firmware

An independent study of the AXIS M3006-V network camera. For board `43714 R4`, the memory, Ethernet and PoE components are described. The photographs show both sides of the board and the package markings. The documents are currently in Russian.

- [Chip report](AXIS-M3006-V-components-ru.md) · [PDF](AXIS-M3006-V-components-ru.pdf) · [Component datasheets](docs/component-sources.md)
- [Camera module connector](docs/camera-module-interface.md) · [Peripherals](docs/peripherals.md) · [M3026-VE and unpopulated footprints](docs/board-m30-comparison.md)
- [Stock boot architecture](docs/boot-architecture.md) · [Map of the official update](docs/firmware-components.md) · [Axis source provenance](docs/vendor-source-provenance.md) · [How the project Linux starts](docs/stage1-artpec4.md)
- [What the project firmware offers](docs/project-firmware-benefits.md) · [Integration test results](docs/integration-test-20261129.md) · [6 December board test](docs/board-test-20261206.md)

## Notes on the firmware and the port

- Stock system: [image metadata](docs/fwinfo.md), [observations during an update](docs/firmware-upgrade-observations.md), [update boundaries](docs/firmware-upgrade-procedure.md), [recovery boot](docs/firmware-recovery.md), [passive Debug console observation](docs/uart-debug-console.md), [video data queue](docs/datacache.md).
- Linux platform: [port](docs/linux-kernel-port.md), [build tools](docs/toolchain.md), [memory](docs/memory-map.md), [NAND reading](docs/stage1-nand.md), [NAND layout](docs/nand-layout.md), [Ethernet](docs/stage1-ethernet.md), [cryptography and DMA](docs/crypto-and-arbiter.md).
- Camera operation: [video modes](docs/camera-imaging-tests.md), [stability](docs/stability-20261129.md), [userland](docs/userland.md), [web interface](docs/webui.md), [applications for the video stream](docs/open-source-camera-projects.md).
- Maintenance: [change review](docs/firmware-security-maintenance.md), [update and rollback plan](docs/firmware-update.md).

## Converting your own frames

The camera sensor (OmniVision OV5653) sits under a Bayer filter: a mosaic of colour filters, one per pixel, repeating in 2×2 squares — on this camera in BGGR order (blue, green / green, red). Green appears twice as often because the eye is most sensitive to it. A raw frame therefore stores one 12-bit brightness value per pixel and only one of the three colours at each point; shown as is, it looks like a grey mosaic. A normal colour image is obtained by demosaicing (computing the two missing colours of each point from its neighbours), then white balance, colour matrix, gamma and noise reduction. In the camera this is done by the ARTPEC-4 image processor; for your own raw frames, the first utility below performs a simple demosaic.

The utilities read a local file and write a PNG. Python 3 is required. For a Bayer frame, the width and height must be even. The first example combines four Bayer samples into one RGB pixel. The second converts packed UYVY at full resolution.

```sh
python3 tools/video-ref/raw2png.py frame.raw 2048 1536 bayer.png --order BGGR
python3 tools/video-ref/yuv2png.py frame.uyvy 1280 720 color.png --order UYVY --step 1
```

## Authorship and licenses

The utilities are distributed under the MIT license. Text, PDF and photographs are under CC BY 4.0, attributed to Sergey Zhukov and contributors. The names Axis and AXIS M3006-V identify the manufacturer and the model of the camera studied. [Utility license](LICENSE) · [Text and photo license](LICENSE-docs)
