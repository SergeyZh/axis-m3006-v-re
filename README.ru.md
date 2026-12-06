[![en](https://img.shields.io/badge/lang-en-blue.svg)](README.md)
[![ru](https://img.shields.io/badge/lang-ru-green.svg)](README.ru.md)

# Плата и прошивка AXIS M3006-V

Независимое исследование сетевой камеры AXIS M3006-V. Для платы `43714 R4` описаны компоненты памяти, Ethernet и PoE. Фотографии показывают обе стороны платы и маркировку корпусов.

- [Отчёт о микросхемах](AXIS-M3006-V-components-ru.md) · [PDF](AXIS-M3006-V-components-ru.pdf) · [Паспорта компонентов](docs/component-sources.md)
- [Разъём модуля камеры](docs/camera-module-interface.md) · [Периферия](docs/peripherals.md) · [M3026-VE и пустые посадочные места](docs/board-m30-comparison.md)
- [Архитектура штатной загрузки](docs/boot-architecture.md) · [Карта официального обновления](docs/firmware-components.md) · [Происхождение исходников Axis](docs/vendor-source-provenance.md) · [Как запускается проектный Linux](docs/stage1-artpec4.md)
- [Что даёт проектная прошивка](docs/project-firmware-benefits.md) · [Результаты интеграционной проверки](docs/integration-test-20261129.md) · [Проверка на плате 6 декабря](docs/board-test-20261206.md)

## Заметки о прошивке и порте

- Штатная система: [метаданные образа](docs/fwinfo.md), [наблюдение при обновлении](docs/firmware-upgrade-observations.md), [границы обновления](docs/firmware-upgrade-procedure.md), [аварийный запуск](docs/firmware-recovery.md), [пассивное наблюдение Debug](docs/uart-debug-console.md), [очередь видеоданных](docs/datacache.md).
- Платформа Linux: [перенос](docs/linux-kernel-port.md), [инструменты сборки](docs/toolchain.md), [память](docs/memory-map.md), [чтение NAND](docs/stage1-nand.md), [разделы NAND](docs/nand-layout.md), [Ethernet](docs/stage1-ethernet.md), [криптография и DMA](docs/crypto-and-arbiter.md).
- Работа камеры: [видеорежимы](docs/camera-imaging-tests.md), [устойчивость](docs/stability-20261129.md), [пользовательская система](docs/userland.md), [веб-интерфейс](docs/webui.md), [приложения для видеопотока](docs/open-source-camera-projects.md).
- Сопровождение: [проверка изменений](docs/firmware-security-maintenance.md), [план обновления и отката](docs/firmware-update.md).

## Преобразование собственных кадров

Сенсор камеры (OmniVision OV5653) закрыт фильтром Байера: мозаикой цветных светофильтров, по одному на пиксель, повторяющихся квадратами 2×2. У этой камеры порядок BGGR (синий, зелёный / зелёный, красный). Зелёных фильтров вдвое больше, потому что глаз сильнее всего чувствителен к зелёному. Поэтому сырой кадр хранит по одному 12-битному значению яркости на пиксель и только один из трёх цветов в каждой точке; показанный как есть, он выглядит серой мозаикой. Обычную цветную картинку получают дебайеризацией (два недостающих цвета каждой точки вычисляются по соседям), затем балансом белого, цветовой матрицей, гаммой и шумоподавлением. В камере это делает процессор изображения ARTPEC-4; для собственных сырых кадров простую дебайеризацию выполняет первая утилита ниже.

Утилиты читают локальный файл и записывают PNG. Для запуска нужен Python 3. Для кадра Bayer ширина и высота должны быть чётными. Первый пример объединяет четыре отсчёта Bayer в один пиксель RGB. Второй преобразует упакованный UYVY с сохранением разрешения.

```sh
python3 tools/video-ref/raw2png.py frame.raw 2048 1536 bayer.png --order BGGR
python3 tools/video-ref/yuv2png.py frame.uyvy 1280 720 color.png --order UYVY --step 1
```

## Авторство и лицензии

Собственные утилиты распространяются под MIT. Текст, PDF и фотографии — под CC BY 4.0, с указанием Sergey Zhukov and contributors. Названия Axis и AXIS M3006-V указывают на производителя и модель исследованной камеры. [Лицензия утилит](LICENSE) · [Лицензия текста и фотографий](LICENSE-docs)
