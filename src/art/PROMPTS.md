# «Железные лорды»: каких картинок ещё не хватает

Уже в игре: пять городов, гербы, места на карте, начальный экран для телефона, стены, дворы, войска, 35 портретов.
Осталось три файла, порядок по пользе. Зиму для городов рисовать не нужно: она получена перекраской.

Приложи к промту любой из своих городов как образец стиля. Готовую картинку пришли в чат с именем файла, резать ничего не надо.

## Сюжет, нужнее всего

Пока в рассказе стоят картины городов и начальный экран. Порядок сцен и тексты: `SC` в `index.html`. Готовый лист разрезать на четыре картины 3:4, записать в `tale/` и вписать их в `SC` вместо временных, портреты у сцен тогда убрать.

### Король — `king.jpg`

**Куда:** портрет Кьяргира, номер 0 (`src/faces.py` берёт его из `lords.jpg`). Стороны 1:1. Образец: `lords.jpg`.

```
A head-and-shoulders portrait of an old king, square 1:1, no text, no frame.
Match the attached reference exactly in style: dark oil painting, visible brushwork, smoky brown-grey background with a few embers, light from the upper left. It is the same man as the first portrait from the left: weathered scarred face, grey braided beard, tired hard eyes, brown fur collar, dark green cloak, round bronze brooch.
Instead of the spiked helmet he wears a crown: a heavy old bronze circlet with short blunt teeth and one band of matte black metal with thin dark red veins, not glowing. Grey hair falls loose under the crown. No helmet, no gemstones, no gold shine. Early medieval, realistic, no magic. The face fills the centre, the whole crown is inside the picture.
```

### Начало рассказа — `tale1.jpg`

**Сцены:** чёрный металл, дружины, король, присяга Монтана. Лист 2 на 2, стороны 3:4. Образец: `lords.jpg` или начальный экран.

```
A single game-art sheet, a clean 2 by 2 grid of four vertical paintings, each one 3:4, equal size, thin plain dark gaps between them, no text, no labels, no numbers.
Style: match the attached reference. Hand-painted dark medieval illustration, oil-like brushwork, fine ink outlines, muted earthy colours, smoky overcast light. Realistic early medieval world: bronze scale armour, leather, wool, fur, round wooden shields, stone and timber castles. Rare armour is matte black metal with thin dark red veins, not glowing. No magic, no plate armour, no gunpowder, no gore, no readable symbols on banners.
Top left, the black metal: a smith and two helpers lift a finished matte black breastplate with dark red veins from an anvil, a tall clay furnace burns behind them, a nobleman in a fur cloak watches.
Top right, private retinues: in the yard of a stone castle a lord on the steps inspects his own line of armed men, spearmen in bronze and a few warriors in black armour, a royal messenger stands ignored at the gate.
Bottom left, the king alone: an old grey-bearded king in a dark green cloak and a heavy bronze crown sits in a half-empty timber hall, a large worn hide map on the table before him, two guards by the door.
Bottom right, the oath: a red-bearded lord in an orange cloak kneels at a castle gate and offers his sword to the same old king, who stands before him, townspeople and warriors watch in silence.
In every painting the main figures are in the upper two thirds, the lower quarter is dark and calm.
```

### Продолжение — `tale2.jpg`

**Сцены:** трое отказали, взятый город (общая для трёх городов), победа, поражение. Лист 2 на 2, стороны 3:4.

```
A single game-art sheet, a clean 2 by 2 grid of four vertical paintings, each one 3:4, equal size, thin plain dark gaps between them, no text, no labels, no numbers.
Style: match the attached reference. Hand-painted dark medieval illustration, oil-like brushwork, fine ink outlines, muted earthy colours, smoky overcast light. Realistic early medieval world: bronze scale armour, leather, wool, fur, round wooden shields, stone and timber castles. Rare armour is matte black metal with thin dark red veins, not glowing. No magic, no plate armour, no gunpowder, no gore, no readable symbols on banners.
Top left, three refusals: three lords stand side by side on a castle wall and look down, one in a crown-like black helmet and a blue cloak, one young and dark-bearded in a teal cloak, one very old with a white beard in a red cloak, below them the king's envoy rides away.
Top right, a taken city: the gate stands open, an old king in a green cloak and a bronze crown rides in at the head of tired warriors, townspeople watch from doorways, evening light.
Bottom left, one crown: the same king stands on a hill above a wide valley with a castle and the sea, four lords' banners of plain colours are lowered around him, pale sunrise through clouds.
Bottom right, the crown has fallen: a heavy bronze crown lies in the mud before a broken burning gate, rain, warriors of another lord walk past it into the city.
In every painting the main figures are in the upper two thirds, the lower quarter is dark and calm.
```

### Казнь — `execution.jpg`

**Сцена:** феодал без города и войска, одна картина на всех, стороны 3:4. Сейчас стоит зимний вид его города. Образец: `lords.jpg`.

```
One vertical painting, 3:4, no text, no frame, no labels.
Style: match the attached reference. Hand-painted dark medieval illustration, oil-like brushwork, fine ink outlines, muted earthy colours, cold overcast winter light. Realistic early medieval world, no magic, no plate armour, no gunpowder, no readable symbols.
A defeated lord in a torn plain cloak, seen from behind, kneels bareheaded on a low wooden platform in a castle yard, his hands tied. His black helmet with thin dark red veins lies on the boards beside him. In front of him an old grey-bearded king in a dark green cloak and a heavy bronze crown stands still and looks down. A hooded man with a long axe waits at the edge with the axe lowered. A silent crowd of townspeople and warriors stands around, light snow.
The moment before, solemn and quiet: no blood, no wound, no blow. The face of the kneeling man is not visible. The main figures are in the upper two thirds, the lower quarter is dark and calm.
```

## 1. Итог боя — `events.jpg`

**Куда:** окно после боя и штурма. Сейчас там портреты и числа.
**Лист:** 2 на 2, стороны 16:9.

```
A single game-art sheet, a clean 2 by 2 grid of four wide paintings, equal size, thin plain dark gaps between them, no text, no labels.
Style: hand-painted dark medieval illustration, oil-like brushwork, muted earthy colours, smoky overcast light, the same mood as the attached reference. Realistic early medieval warriors in bronze scale armour, leather, wool cloaks and nasal helmets, round wooden shields, spears, bows. No magic, no plate armour, no gunpowder, no gore, no readable symbols on flags.
Top left, victory in the field: a small war band on a low hill at dawn raises spears, tired and relieved, a rider in the middle lowers his sword, broken shields in the grass.
Top right, retreat: a beaten band walks away along a muddy road in the rain, a wounded man leans on a comrade, one rider looks back.
Bottom left, assault on a wall: attackers with ladders and a log ram under a stone wall with a timber gate, archers shoot from the battlements, smoke behind the wall.
Bottom right, a taken castle: the gate stands open, victors ride through into the yard, townspeople watch in silence from doorways, evening light.
Wide compositions, main action in the centre, faces not in close-up.
```

## 2. Вещи и ресурсы — `items.jpg`

**Куда:** кузница, склад, лист рагвара, верхняя доска. Сейчас вещи сделаны трёхмерными и мелко читаются хуже портретов.
**Лист:** 4 на 4, стороны 1:1.

```
A single sheet of sixteen game inventory icons, a clean 4 by 4 grid, one object per cell, every object centred, same scale, large, not touching the cell borders. Plain flat background of one single colour, mid grey-green #7d8468, no gradients, no cast shadows on the background, no frames, no text, no numbers.
Style: hand-painted realistic medieval game icons, fine dark outline, worn materials, light from the upper left, matching the attached reference. Two metals only: old warm bronze, and "agnestia", a matte black metal with thin dark red veins, not glowing.
Row 1: bronze nasal helmet with a mail neck guard; black agnestia helmet of the same shape with a short crest; bronze scale cuirass on leather; black agnestia cuirass with layered shoulder plates.
Row 2: pair of bronze greaves with leather straps; pair of black agnestia greaves; bronze sword, diagonal, point up right; black agnestia sword with a bronze hilt, diagonal, point up right.
Row 3: bronze bearded axe, diagonal; black agnestia bearded axe, diagonal; short bronze-tipped spear, diagonal, thick shaft, large blade; short black-tipped agnestia spear, diagonal, thick shaft, large blade.
Row 4: bundle of five arrows with black agnestia heads; heap of raw black ore with dark red veins; small pile of old gold coins; stack of three reddish bronze ingots.
```

## 3. Начальный экран для компьютера — `start_h.jpg`

**Куда:** первое, что видит игрок на компьютере. Сейчас там стоит город Йольт.
**Одна картинка**, стороны 16:9. Приложи свой начальный экран для телефона как образец.

```
Key art for a medieval strategy game, one single continuous scene, horizontal 16:9, hand-painted dark illustration, oil-like brushwork, muted earthy colours, smoky overcast evening light, matching the attached reference. On the left third a lone commander on a brown horse, seen from behind, in a fur cloak and a dark spiked helmet, stands on a rocky rise and looks into a wide valley. On the right third, far below, a stone castle with green roofs by a cold sea, a mine with ore carts, tall clay furnaces with windmills and thin smoke, a winding road with a small convoy. Realistic early medieval world, no magic, no modern details, no text, no logo, not a collage, no split panels.
The middle third is calm, misty and low in contrast, a menu panel will be placed there.
```
