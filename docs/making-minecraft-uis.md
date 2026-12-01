# Making Minecraft UIs: a tutorial built on the OmniPack screen

This is a hands-on guide to building screens in a NeoForge 1.21.1 mod. It uses real code from the Phoenix suite as its
examples, mainly `OmniPackScreen` and `OmniPackMenu` in PhoenixCore
(`integration/gregpacks/common/inventory/`). Read this next to that code, and change things to see what happens.

It covers plain vanilla-style screens (`GuiGraphics`). GregTech machine UIs use LDLib (1.21.1) or MUI2 (1.20.1); the
ideas in parts 1, 2 and 7 carry over, but the widget code does not. See "Where next" at the end.

Contents

1. The two halves: menu and screen
2. A minimal container screen
3. Drawing: `GuiGraphics`, `fill`, bevels and themes
4. Slots: showing, hiding and moving them
5. Input: clicks, buttons and sending packets
6. Syncing data from server to client
7. Layout that does not look wonky
8. Scaling, small windows and EMI
9. Popups, tabs and tooltips
10. A checklist, and common mistakes

---

## 1. The two halves: menu and screen

A container UI is two objects that live on different sides.

| | Class | Lives on | Job |
|---|---|---|---|
| **Menu** | `extends AbstractContainerMenu` | server **and** client | Owns the slots and their rules (`mayPlace`, `quickMoveStack`), syncs data. |
| **Screen** | `extends AbstractContainerScreen<M>` | client only | Draws, handles the mouse and keyboard. Never changes items itself. |

The golden rule: **the client asks, the server decides.** When the player clicks a "Sort" button, the screen sends a
packet; the server changes the items; the menu syncs the result back. If the screen changed the items on its own,
the client and server would disagree, and the items would "snap back".

Because the menu exists on both sides, it has two constructors:

```java
// server: built by the code that opens the menu, with real data
public OmniPackMenu(int id, Inventory playerInv, OmniPackInventory pack, ..., OmniPackTier tier) { ... }

// client: built from a buffer the server wrote when it opened the menu
public OmniPackMenu(int id, Inventory playerInv, FriendlyByteBuf buf) {
    this(id, playerInv, new OmniPackInventory(buf.readShort()), ..., OmniPackTier.values()[buf.readByte()], ...);
}
```

The client constructor has to read **exactly what the server wrote, in the same order**. In OpenPackHelper the server
writes `slots, maxUpgrades, tier, hasCrafting, slotIndex`; the client reads the same five values in the same order.
Add a value on one side and forget the other, and the screen corrupts or the client disconnects. This is the most
common mistake when extending a menu.

## 2. A minimal container screen

A screen needs three things: a menu type, a screen registration, and the class itself.

```java
public class MyScreen extends AbstractContainerScreen<MyMenu> {

    public MyScreen(MyMenu menu, Inventory inv, Component title) {
        super(menu, inv, title);
        imageWidth = 176;   // size of YOUR panel, not the window
        imageHeight = 166;
    }

    @Override
    protected void renderBg(GuiGraphics g, float partialTick, int mouseX, int mouseY) {
        // leftPos/topPos = where the panel starts, already centered by init()
        g.fill(leftPos, topPos, leftPos + imageWidth, topPos + imageHeight, 0xFFC6C6C6);
    }

    @Override
    public void render(GuiGraphics g, int mx, int my, float pt) {
        super.render(g, mx, my, pt);     // background, slots, items
        renderTooltip(g, mx, my);        // hovered item tooltip, always last
    }
}
```

Register it on the client with the `RegisterMenuScreensEvent`:

```java
event.register(MY_MENU.get(), MyScreen::new);
```

`render()` order matters. Whatever you draw later appears on top. The usual order is: background, slots and items,
your extra widgets, then tooltips last.

## 3. Drawing: `GuiGraphics`, `fill`, bevels and themes

Everything on screen is drawn through `GuiGraphics`:

- `g.fill(x1, y1, x2, y2, argb)` fills a rectangle. **Note: the arguments are two corners, not x, y, width, height.**
- `g.drawString(font, text, x, y, color, shadow)` draws text. A line of text is 8 pixels tall (9 with spacing).
- `g.blit(...)` draws part of a texture. Use it when you have real art.
- `g.renderItem(stack, x, y)` draws an item icon (16x16).
- `g.pose()` is the matrix stack. `pushPose()`, `scale()`, `translate()`, `popPose()` change how everything drawn between
  them is placed.

Colors are `0xAARRGGBB`. Forgetting the alpha (`0xC6C6C6`) draws nothing, because alpha 0 is fully transparent. Use
`0xFFC6C6C6`.

### A bevel without any textures

The OmniPack screen draws all of its panels with `fill()` calls, so it works with any theme colors and needs no art:

```java
private void bevel(GuiGraphics g, int x, int y, int w, int h) {
    g.fill(x, y, x + w, y + 1, cDark);          // top edge
    g.fill(x, y, x + 1, y + h, cDark);          // left edge
    g.fill(x, y + h - 1, x + w, y + h, cLight); // bottom edge
    g.fill(x + w - 1, y, x + w, y + h, cLight); // right edge
}
```

Dark on the top and left, light on the bottom and right, makes a surface look raised. Swap them and it looks pressed
in. That is the whole trick. The "slot inset" is the same idea, with a darker fill inside.

### Use theme colors, not hard-coded ones

Do not scatter `0xFF8B8B8B` through your screen. Read colors once from the theme and give them names:

```java
PhoenixTheme t = PhoenixTheme.current();
cBg    = t.panel.getColor();
cDark  = t.border.getColor();
cLight = t.textDim.getColor();
cText  = t.text.getColor();
```

Then a player's theme choice changes your screen too, and you can rebalance the look from one place.

## 4. Slots: showing, hiding and moving them

Slots belong to the **menu**, but the screen decides where they sit. A slot has public `x` and `y` fields, relative to
`leftPos`/`topPos`. Moving a slot is how popups and tabs work.

Vanilla cannot hide a slot, so the pack uses a small trick (`HideableSlot`): a hidden slot is moved far off screen
(`-10000`), and `show()` moves it back. Because it is off screen it cannot be hovered or clicked.

```java
menu.getHideableSlot(i).moveTo(x, y);   // remember where it should go
menu.getHideableSlot(i).show();         // actually put it there
menu.getHideableSlot(i).hide();         // park it off screen
```

Two things to remember:

- A new slot starts visible at its constructor position. If it belongs in a closed popup, **hide it in `init()`**, or it
  shows up at the top-left corner of the screen.
- You draw the slot's background (the inset box) yourself, because the slot only supplies the position and the item. The
  screen's `renderBg` loops over the visible slots and draws one inset per slot.

The menu also needs to know about every slot for `quickMoveStack` (shift-click). When you add slots, check the index
ranges in that method. That is why the crafting module changed the player range from "everything after the upgrades"
to "the next 36 slots".

## 5. Input: clicks, buttons and sending packets

Vanilla screens give you `mouseClicked(x, y, button)`. A button is just a rectangle you test against:

```java
private boolean in(double mx, double my, int x, int y, int w, int h) {
    return mx >= x && mx < x + w && my >= y && my < y + h;
}

@Override
public boolean mouseClicked(double mx, double my, int btn) {
    if (btn == 0 && in(mx, my, sortX(), sortY(), SORT_W, SORT_H)) {
        PacketDistributor.sendToServer(new CPacketPackAction(PackActions.SORT));
        return true;                       // we used the click; do not pass it on
    }
    return super.mouseClicked(mx, my, btn);   // slots, vanilla behaviour
}
```

Return `true` when you handled the click, and let everything else fall through to `super`, or slots stop working.

### The packet

A packet is a small record with an encoder and a decoder. The pack uses one generic action packet:

```java
buf.writeByte(action);   // which button
buf.writeByte(arg);      // which thing (module id, filter cell...)
```

Register it once (`GregPacksNetwork.register`) and handle it on the server in `PackActions.run(...)`. The server must
**check everything again**: is the right menu open, is the index in range, is there a pack. Never trust a client.

### Drawing "pressed" and "hover" states

A button that does not react feels dead. Check the mouse in the render method and change the fill:

```java
boolean hot = in(mx, my, bx, by, w, h);
g.fill(bx, by, bx + w, by + h, hot ? cLight : cSlot);
```

## 6. Syncing data from server to client

The screen needs to show fluid, energy, settings and so on, which only the server knows. For small numbers, use
`ContainerData`:

```java
private final ContainerData fluidData = new SimpleContainerData(4);
...
addDataSlots(fluidData);                 // in the constructor, on both sides
fluidData.set(0, amount >> 16);          // server: set values
int amount = fluidData.get(0) << 16 ...  // client: read them
```

The catch: values travel as **16-bit shorts**. A number that needs more room is split in two, a high half and a low
half, and joined again on the client. The pack does this for fluid amounts, EU and the magnet-filter item ids. Also
scale down big numbers (EU is divided by 100 before sending).

Call the syncing code from `broadcastChanges()`, which the server runs every tick the menu is open. The client reads
the values with plain getters on the menu, and the screen asks the menu for them each frame.

For things that do not fit in numbers (a fluid's identity, long lists), send a small custom packet to the client, as
`SPacketFluidSync` does.

## 7. Layout that does not look wonky

Most ugly UIs are not about colors. They are about spacing. A few rules fix most of it.

1. **One spacing unit.** The pack screen uses `PAD = 7`, slot size `SS = 18`, popup padding `UP_PAD = 6`. Every gap is
   one of these or a multiple of them. When you add something, you pick a spacing from the list; you do not invent a
   new number.
2. **Align edges.** Things in the same column share a left edge. The title, the slot rows and the divider all start at
   `leftPos + PAD`.
3. **Group by closeness.** Things that belong together are closer to each other than to other things. A label sits next
   to its own button, with a bigger gap before the next row.
4. **Use dividers sparingly.** A one-pixel line (`g.fill(x, y, x2, y + 1, cDark)`) between sections is enough. Boxes
   around everything look busy.
5. **Compute, do not hard-code.** The pack height depends on the number of slot rows, so
   `imageHeight = PAD + 10 + packRows * SS + ...` is calculated. Then a bigger pack tier just works.
6. **Make a layout method.** The pack's `layoutPopups()` calculates every popup position in one place. Draw code and
   click code both read those numbers, so they cannot drift apart. The most common bug in hand-made UIs is a button that
   is drawn in one place and clickable in another, because both were typed out separately.

Try this exercise: take a screen you have made, write down every x and y as an expression of `PAD`, `SS` and a few named
sizes, and see how many magic numbers disappear.

## 8. Scaling, small windows and EMI

The pack screen draws on a "virtual" canvas of size `vw` x `vh` and scales the whole thing so it fits small windows:

```java
g.pose().pushPose();
g.pose().scale(uiScale, uiScale, 1f);
... draw everything in virtual coordinates ...
g.pose().popPose();
```

Because of this, mouse positions are divided by `uiScale` before being used (`mouseClicked(rmx / uiScale, ...)`). If you
scale your drawing and forget to scale the mouse, every button is off.

Other details that matter in a real pack:

- **Snap the scale** to a whole number of real pixels (`PixelScale.snap`), or text turns blurry.
- **Reserve room for EMI.** EMI draws a bar along the bottom (`PixelScale.bottomReserve()`), so the screen shifts up
  when it is loaded.
- **Report your real bounds** to recipe viewers. `getFullBoundsPx()` includes the tabs, the bars and any open popup, so
  EMI keeps its panels out of the way. Without it, the recipe list draws over your UI.
- **Draw tooltips outside the scaled area** (the pack defers them) or they shrink with everything else.

Always test at the smallest GUI scale and at a tiny window. Most layout bugs only show up there.

## 9. Popups, tabs and tooltips

**Tabs** are just rectangles above the panel and a boolean. Clicking toggles the flag, and the flag decides whether the
popup is drawn and whether its slots are shown.

```java
upOpen = !upOpen;
layoutPopups();
if (upOpen) openPopup(); else hideUpSlots();
```

**Popups** are a filled rectangle with a bevel, drawn after the main panel, with their slots moved inside them. Two
traps:

- Clicks inside a popup count as "outside the window" unless you tell the screen otherwise. Override
  `hasClickedOutside` so a click on empty popup space does not drop the item on the cursor.
- A popup that gets taller can run off the screen. The pack moves the crafting popup to the other side when the
  upgrades popup is too tall. Always ask: what happens when this grows?

**Tooltips**: build a `List<Component>` when the mouse is over something and draw it last
(`g.renderComponentTooltip(font, lines, mx, my)`). Use them whenever a button is just an icon or one letter. A "+" with
a tooltip is fine; a "+" without one is a mystery.

## 10. A checklist, and common mistakes

Before you call a screen done:

- [ ] Server writes and client reads the same buffer fields, in the same order.
- [ ] Every button has a hover state, and ideally a tooltip.
- [ ] Every click handler is validated on the server.
- [ ] Hidden slots are hidden in `init()`.
- [ ] `quickMoveStack` was re-checked after adding slots.
- [ ] Works at the smallest GUI scale and in a small window.
- [ ] EMI/JEI do not overlap it (bounds reported).
- [ ] Colors come from the theme, spacing from named constants.
- [ ] Draw coordinates and click coordinates come from the same method.

Common mistakes

| Symptom | Likely cause |
|---|---|
| Nothing draws | Color has no alpha (`0xC6C6C6` instead of `0xFFC6C6C6`). |
| `fill` draws the wrong size | Passed width and height where it wants corner coordinates. |
| Buttons are slightly off at some sizes | Mouse not divided by the UI scale. |
| Items vanish or duplicate | The screen changed items instead of asking the server. |
| Crash when opening | Client constructor reads a different buffer than the server wrote. |
| Slot appears at top-left | A slot meant for a popup was never hidden. |
| Clicking a popup drops the held item | `hasClickedOutside` does not include the popup. |
| Numbers wrong above ~32k | `ContainerData` shorts overflowed; split into two halves. |
| Shift-click puts items in the wrong place | `quickMoveStack` index ranges not updated. |

## Where next

- **Read the real thing.** Open `OmniPackScreen.java` and trace one feature end to end, such as the Sort button: the
  field constants, `renderSortButton`, the click check in `mouseClicked`, `CPacketPackAction`, `PackActions.sort`.
  Then do the same for the magnet filter, which touches every part of this guide.
- **Practice project.** Build a "settings screen" with three tabs, a list of toggles and a scrolling list, using only
  `fill`, `drawString` and the helper methods above. Then give it the theme colors.
- **Widget frameworks.** For GregTech machine UIs, learn LDLib (1.21.1) and MUI2 (1.20.1). They give you buttons, scroll
  groups, text fields and sync handlers so you do not write the click rectangles yourself, which is worth it for big
  UIs. The layout and sync ideas in this guide still apply.
- **Design reading.** *Refactoring UI*, *The Non-Designer's Design Book*, and the Game UI Database (gameuidatabase.com)
  for real examples of inventory and crafting layouts.
