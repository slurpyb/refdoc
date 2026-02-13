# Color Picker (WIP)

An input component for selecting and manipulating color values.

```tsx
'use client'
import { parseColor } from '@ark-ui/react/color-picker'
import { ColorPicker } from '@/components/ui'

export const App = () => {
  return (
    <ColorPicker.Root defaultValue={parseColor('#eb5e41')}>
      <ColorPicker.Label>Color</ColorPicker.Label>
      <ColorPicker.Control>
        <ColorPicker.ChannelInput channel="hex" />
        <ColorPicker.ChannelInput channel="alpha" />
        <ColorPicker.ValueText />
        <ColorPicker.Trigger>
          <ColorPicker.TransparencyGrid />
          <ColorPicker.ValueSwatch />
        </ColorPicker.Trigger>
      </ColorPicker.Control>
      <ColorPicker.Positioner>
        <ColorPicker.Content>
          <ColorPicker.FormatTrigger>Toggle ColorFormat</ColorPicker.FormatTrigger>
          <ColorPicker.FormatSelect />
          <ColorPicker.Area>
            <ColorPicker.AreaBackground />
            <ColorPicker.AreaThumb />
          </ColorPicker.Area>
          <ColorPicker.ChannelSlider channel="hue">
            <ColorPicker.ChannelSliderTrack />
            <ColorPicker.ChannelSliderThumb />
          </ColorPicker.ChannelSlider>
          <ColorPicker.ChannelSlider channel="alpha">
            <ColorPicker.TransparencyGrid />
            <ColorPicker.ChannelSliderTrack />
            <ColorPicker.ChannelSliderThumb />
          </ColorPicker.ChannelSlider>
          <ColorPicker.SwatchGroup>
            <ColorPicker.SwatchTrigger value="red">
              <ColorPicker.Swatch value="red">
                <ColorPicker.SwatchIndicator>✓</ColorPicker.SwatchIndicator>
              </ColorPicker.Swatch>
            </ColorPicker.SwatchTrigger>
            <ColorPicker.SwatchTrigger value="blue">
              <ColorPicker.Swatch value="blue">
                <ColorPicker.SwatchIndicator>✓</ColorPicker.SwatchIndicator>
              </ColorPicker.Swatch>
            </ColorPicker.SwatchTrigger>
            <ColorPicker.SwatchTrigger value="green">
              <ColorPicker.Swatch value="green">
                <ColorPicker.SwatchIndicator>✓</ColorPicker.SwatchIndicator>
              </ColorPicker.Swatch>
            </ColorPicker.SwatchTrigger>
          </ColorPicker.SwatchGroup>
          <ColorPicker.View format="rgba">
            <ColorPicker.ChannelInput channel="hex" />
            <ColorPicker.ChannelInput channel="alpha" />
          </ColorPicker.View>
          <ColorPicker.View format="hsla">
            <ColorPicker.ChannelInput channel="hue" />
            <ColorPicker.ChannelInput channel="saturation" />
            <ColorPicker.ChannelInput channel="lightness" />
          </ColorPicker.View>
          <ColorPicker.EyeDropperTrigger>Pick color</ColorPicker.EyeDropperTrigger>
        </ColorPicker.Content>
      </ColorPicker.Positioner>
      <ColorPicker.HiddenInput />
    </ColorPicker.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Color-picker component to your project:

```bash
npx @park-ui/cli add color-picker
```

## Usage

```tsx
import { ColorPicker } from '@/components/ui'
```

```tsx
<ColorPicker.Root>
  <ColorPicker.Control>
    <ColorPicker.ChannelInput channel="hex" />
    <ColorPicker.Trigger>
      <ColorPicker.Swatch value="#000000" />
    </ColorPicker.Trigger>
  </ColorPicker.Control>
</ColorPicker.Root>
```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `closeOnSelect` | false | `boolean`<br/>Whether to close the color picker when a swatch is selected |
| `defaultFormat` | \rgba\ | `ColorFormat`<br/>The initial color format when rendered.
Use when you don't need to control the color format of the color picker. |
| `defaultValue` | #000000 | `Color`<br/>The initial color value when rendered.
Use when you don't need to control the color value of the color picker. |
| `lazyMount` | false | `boolean`<br/>Whether to enable lazy mounting |
| `openAutoFocus` | true | `boolean`<br/>Whether to auto focus the color picker when it is opened |
| `skipAnimationOnMount` | false | `boolean`<br/>Whether to allow the initial presence animation. |
| `unmountOnExit` | false | `boolean`<br/>Whether to unmount on exit. |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `defaultOpen` | - | `boolean`<br/>The initial open state of the color picker when rendered.
Use when you don't need to control the open state of the color picker. |
| `disabled` | - | `boolean`<br/>Whether the color picker is disabled |
| `format` | - | `ColorFormat`<br/>The controlled color format to use |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{ root: string; control: string; trigger: string; label: string; input: string; hiddenInput: string; content: string; area: string; areaGradient: string; positioner: string; formatSelect: string; areaThumb: string; channelInput: (id: string) => string; channelSliderTrack: (id: ColorChannel) => string; channe...`<br/>The ids of the elements in the color picker. Useful for composition. |
| `immediate` | - | `boolean`<br/>Whether to synchronize the present change immediately or defer it to the next frame |
| `initialFocusEl` | - | `() => HTMLElement | null`<br/>The initial focus element when the color picker is opened. |
| `inline` | - | `boolean`<br/>Whether to render the color picker inline |
| `invalid` | - | `boolean`<br/>Whether the color picker is invalid |
| `name` | - | `string`<br/>The name for the form input |
| `onExitComplete` | - | `VoidFunction`<br/>Function called when the animation ends in the closed state |
| `onFocusOutside` | - | `(event: FocusOutsideEvent) => void`<br/>Function called when the focus is moved outside the component |
| `onFormatChange` | - | `(details: FormatChangeDetails) => void`<br/>Function called when the color format changes |
| `onInteractOutside` | - | `(event: InteractOutsideEvent) => void`<br/>Function called when an interaction happens outside the component |
| `onOpenChange` | - | `(details: OpenChangeDetails) => void`<br/>Handler that is called when the user opens or closes the color picker. |
| `onPointerDownOutside` | - | `(event: PointerDownOutsideEvent) => void`<br/>Function called when the pointer is pressed down outside the component |
| `onValueChange` | - | `(details: ValueChangeDetails) => void`<br/>Handler that is called when the value changes, as the user drags. |
| `onValueChangeEnd` | - | `(details: ValueChangeDetails) => void`<br/>Handler that is called when the user stops dragging. |
| `open` | - | `boolean`<br/>The controlled open state of the color picker |
| `positioning` | - | `PositioningOptions`<br/>The positioning options for the color picker |
| `present` | - | `boolean`<br/>Whether the node is present (controlled by the user) |
| `readOnly` | - | `boolean`<br/>Whether the color picker is read-only |
| `required` | - | `boolean`<br/>Whether the color picker is required |
| `value` | - | `Color`<br/>The controlled color value of the color picker |

### Area

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `xChannel` | - | `ColorChannel` |
| `yChannel` | - | `ColorChannel` |

### ChannelInput

| Prop | Default | Type |
| --- | --- | --- |
| `channel`* | - | `ExtendedColorChannel` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `orientation` | - | `Orientation` |

### ChannelSlider

| Prop | Default | Type |
| --- | --- | --- |
| `channel`* | - | `ColorChannel` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `orientation` | - | `Orientation` |

### Swatch

| Prop | Default | Type |
| --- | --- | --- |
| `value`* | - | `string | Color`<br/>The color value |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `respectAlpha` | - | `boolean`<br/>Whether to include the alpha channel in the color |

### SwatchTrigger

| Prop | Default | Type |
| --- | --- | --- |
| `value`* | - | `string | Color`<br/>The color value |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `disabled` | - | `boolean`<br/>Whether the swatch trigger is disabled |

### TransparencyGrid

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `size` | - | `string` |

### ValueSwatch

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `respectAlpha` | - | `boolean`<br/>Whether to include the alpha channel in the color |

### ValueText

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `format` | - | `ColorStringFormat` |

### View

| Prop | Default | Type |
| --- | --- | --- |
| `format`* | - | `ColorFormat` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |