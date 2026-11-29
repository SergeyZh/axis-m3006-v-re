# Микросхемы платы AXIS M3006-V

Независимое исследование одного экземпляра. На наклейке основной платы читается `43714 R4` (кадр [1286](photo/1286-board-id-43714-r4.jpeg)). На плате установлены процессор ARTPEC-4, четыре корпуса DDR2 общей ёмкостью 512 МиБ и NAND ёмкостью 128 МиБ. Объёмы совпадают со спецификацией камеры. [Паспорт Axis](https://www.axis.com/dam/public/b1/d1/12/axis-m3006-v-network-camera-en-US-207614.pdf)

## Процессор и память

![Сторона платы с процессором и батареей](photo/1279-overview-artpec4-and-battery-side.jpeg) ![Сторона платы с microSD и сетевым кабелем](photo/1278-overview-microsd-and-cable-side.jpeg)

Слева — сторона с батареей и ARTPEC-4 (1279). Справа — другая сторона той же платы с microSD, сетевым кабелем и площадками Debug (1278). Фон и идентификаторы экземпляра закрыты в публичных снимках.

| Компонент | Как опознан | Назначение |
|---|---|---|
| Axis ARTPEC-4 | На крупном центральном корпусе читается ARTPEC-4 ([1283](photo/1283-axis-artpec4-processor.jpeg)). | SoC выполняет программы камеры, обрабатывает кадры и кодирует видео. [Анонс Axis](https://www.axis.com/files/press_releases/us/pr_2391_en_us_20120111.pdf) |
| Nanya NT5TU128M8HE-AC | Два корпуса на каждой стороне. Маркировка читается рядом с площадками Debug ([1275](photo/1275-ddr2-nanya-debug-pads.jpeg)) и рядом с ARTPEC-4 ([1285](photo/1285-ddr2-nanya-pair-processor-side.jpeg)). | DDR2 SDRAM. Четыре корпуса по 128 МиБ (128 М × 8 бит) дают 512 МиБ. [Семейство Nanya](https://www.nanya.com/en/Product/3781/NT5TU128M8HE-ACI) |
| cFeon EN27LN1G08-25TIP | Длинный корпус TSOP-48 между батареей и двумя стабилизаторами ([1284](photo/1284-cfeon-nand-dual-lm20143.jpeg)). | Параллельная NAND с 8-битной шиной, 1 Гбит (128 МиБ основной области). [Паспорт Eon](https://datasheet.octopart.com/EN27LN1G08-25TIP-Eon-Silicon-Solution-datasheet-182244068.pdf) |

## Ethernet и согласование сигналов

![PHY Ethernet и преобразователь логических уровней](photo/1282-bcm5241-phy-wt245-lcsb.jpeg) ![Трансформаторы Ethernet и PoE](photo/1273-ethernet-and-poe-transformers.jpeg)

Слева — Ethernet PHY с обвязкой (1282). Справа — сетевой трансформатор под проводами и два магнитных компонента питания (1273).

| Компонент | Как опознан | Назначение |
|---|---|---|
| Broadcom BCM5241A1MLG | Строки `BCM5241` и `A1MLG` возле малых корпусов WT245 и LCSB ([1282](photo/1282-bcm5241-phy-wt245-lcsb.jpeg)). | PHY для 10BASE-T и 100BASE-TX, с автоматическим выбором пар приёма и передачи. [Broadcom Product Brief](https://docs.broadcom.com/doc/12358209) |
| Bothhand TS8019M HF | Маркировка под проводами сетевого кабеля ([1273](photo/1273-ethernet-and-poe-transformers.jpeg)). | Трансформаторы дают гальваническую развязку сигнальных пар Ethernet. [Bothhand](https://www.bothhandusa.com/datasheets/filter-transformer/voice-over-ip/TS8019M-HF-RevA00-090721.pdf) |
| Предположительно Semtech RClamp3304N | Код `3304N`, форма корпуса и положение возле TS8019M согласуются с паспортом ([1274](photo/1274-ethernet-protection-3304n.jpeg)). | Малоёмкостная сборка для защиты четырёх линий. Рабочее напряжение исполнения 3304N — 3,3 В. [Semtech](https://www.semtech.com/products/circuit-protection/low-capacitance/rclamp3304n) |
| Texas Instruments SN74AVC4T245 | Код `WT245` и логотип TI в верхней правой части кадра [1282](photo/1282-bcm5241-phy-wt245-lcsb.jpeg). | Согласует логические уровни четырёх сигналов. Назначение линий платы по фото остаётся неизвестным. [Паспорт TI](https://www.ti.com/lit/ds/symlink/sn74avc4t245.pdf) |

## Питание

![Входной контроллер PoE и оптопара](photo/1287-poe-tps23757-fod2712a.jpeg) ![NAND и два понижающих преобразователя](photo/1284-cfeon-nand-dual-lm20143.jpeg)

Слева — контроллер PoE и светлый корпус оптической обратной связи (1287). Справа от NAND — два одинаковых понижающих преобразователя (1284). Для всей камеры Axis указывает PoE Type 1, класс 2, потребление до 4,5 Вт. [Паспорт Axis](https://www.axis.com/dam/public/b1/d1/12/axis-m3006-v-network-camera-en-US-207614.pdf)

| Компонент | Как опознан | Назначение |
|---|---|---|
| Texas Instruments TPS23757 | Код на корпусе рядом с оптопарой ([1287](photo/1287-poe-tps23757-fod2712a.jpeg)). | Интерфейс PoE с ограничением пускового тока и контроллером DC/DC. [Паспорт TI](https://www.ti.com/lit/ds/symlink/tps23757.pdf) |
| Fairchild FOD2712A | `2712A` на светлом корпусе над TPS23757 ([1287](photo/1287-poe-tps23757-fod2712a.jpeg)). | Передаёт сигнал об отклонении выходного напряжения через барьер изоляции. [Паспорт onsemi](https://www.onsemi.com/pdf/datasheet/fod2712a-d.pdf) |
| National Semiconductor LM20143MH | Два корпуса справа от NAND с маркировкой `20143 / MH` ([1284](photo/1284-cfeon-nand-dual-lm20143.jpeg)). | Синхронные понижающие DC/DC, каждый рассчитан на ток до 3 А. Выходы зависят от внешних резисторов. [Паспорт TI](https://www.ti.com/lit/ds/symlink/lm20143.pdf) |
| LP3985IM5-2.5 | Пять выводов и код `LCSB` рядом с PHY ([1282](photo/1282-bcm5241-phy-wt245-lcsb.jpeg)). | Линейный стабилизатор 2,5 В, до 150 мА. Соединение с PHY требует проверки. [Паспорт TI](https://www.ti.com/lit/ds/symlink/lp3985.pdf) |
| Texas Instruments CSD17307Q5A | Код `CSD17307` и логотип TI ([1280](photo/1280-csd17307-mosfet-view-1.jpeg), [1281](photo/1281-csd17307-mosfet-view-2.jpeg)). | N-канальный MOSFET на 30 В. Конкретное включение пока не установлено. [Паспорт TI](https://www.ti.com/lit/ds/symlink/csd17307q5a.pdf) |
| Coilcraft POE13P-33L | Крупный корпус с маркировкой Coilcraft ([1273](photo/1273-ethernet-and-poe-transformers.jpeg)). | Трансформатор обратноходового преобразователя. 3,3 В при 4 А — справочный режим трансформатора. [Паспорт Coilcraft](https://www.coilcraft.com/en-us/products/transformers/power-transformers/power-over-ethernet/poexxp/) |
| Coilcraft FA2659-AL | Код `FA2659 / -AL` рядом с силовым трансформатором ([1271](photo/1271-poe-so8-r220-view-1.jpeg), [1273](photo/1273-ethernet-and-poe-transformers.jpeg)). | Изолированный импульсный трансформатор управления затвором, отношение витков 1:1. [Coilcraft](https://www.coilcraft.com/en-us/products/transformers/power-transformers/gate-drive/fa2659/) |

На восьмивыводном корпусе у R220 виден только фрагмент «…48…» ([1271](photo/1271-poe-so8-r220-view-1.jpeg), [1272](photo/1272-poe-so8-r220-view-2.jpeg)). У соседнего с WT245 миниатюрного корпуса читается «XAAC / EAP» ([1282](photo/1282-bcm5241-phy-wt245-lcsb.jpeg)). Обе модели остаются неустановленными. Сам датчик изображения находится на съёмном модуле, его маркировка в серии кадров не видна.

## Указатель фотографий

![Маркировка платы 43714 R4](photo/1286-board-id-43714-r4.jpeg) ![Разъём модуля с отметками контактных позиций](photo/1277-contact-count.jpeg)

Слева — модель и ревизия платы (1286). Справа — увеличенный фрагмент разъёма модуля с отметками для подсчёта контактов (1277).

| Кадр | Участок платы |
|---|---|
| [1270](photo/1270-ddr2-nanya-pair-microsd-side.jpeg) | Два корпуса DDR2 на стороне microSD |
| [1271](photo/1271-poe-so8-r220-view-1.jpeg), [1272](photo/1272-poe-so8-r220-view-2.jpeg) | Восьмивыводной корпус у R220 |
| [1273](photo/1273-ethernet-and-poe-transformers.jpeg), [1274](photo/1274-ethernet-protection-3304n.jpeg) | Трансформаторы и защита линий Ethernet |
| [1275](photo/1275-ddr2-nanya-debug-pads.jpeg), [1276](photo/1276-pushbutton-board-edge.jpeg) | DDR2 у площадок Debug и кнопка у края платы |
| [1277](photo/1277-camera-module-connector-30pin.jpeg), [1278](photo/1278-overview-microsd-and-cable-side.jpeg) | Разъём сменного модуля и обзор стороны microSD |
| [1279](photo/1279-overview-artpec4-and-battery-side.jpeg), [1283](photo/1283-axis-artpec4-processor.jpeg) | Сторона процессора и крупный план ARTPEC-4 |
| [1280](photo/1280-csd17307-mosfet-view-1.jpeg), [1281](photo/1281-csd17307-mosfet-view-2.jpeg) | Два вида N-канального MOSFET |
| [1282](photo/1282-bcm5241-phy-wt245-lcsb.jpeg) | PHY, преобразователь уровней и стабилизатор |
| [1284](photo/1284-cfeon-nand-dual-lm20143.jpeg), [1285](photo/1285-ddr2-nanya-pair-processor-side.jpeg) | NAND, стабилизаторы и пара DDR2 со стороны процессора |
| [1286](photo/1286-board-id-43714-r4.jpeg), [1287](photo/1287-poe-tps23757-fod2712a.jpeg) | Номер платы и ревизия, входная часть PoE |

[Источники и область применимости](docs/component-sources.md) · [Разъём модуля и подсчёт контактов](docs/camera-module-interface.md)
