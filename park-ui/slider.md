# Slider

A form input component for selecting values from a continuous range.

```tsx
import { Slider } from '@/components/ui'

export const App = () => {
  return (
    <Slider.Root width="sm" defaultValue={[40]}>
      <Slider.Control>
        <Slider.Track>
          <Slider.Range />
        </Slider.Track>
        <Slider.Thumbs />
      </Slider.Control>
    </Slider.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Slider component to your project:

```bash
npx @park-ui/cli add slider
```

## Usage

```tsx
import { Slider } from '@/components/ui'
```

```tsx
<Slider.Root>
  <Slider.Label />
  <Slider.ValueText />
  <Slider.Control>
    <Slider.Track>
      <Slider.Range />
    </Slider.Track>
    <Slider.Thumb>
      <Slider.DraggingIndicator />
      <Slider.HiddenInput />
    </Slider.Thumb>
    <Slider.MarkerGroup>
      <Slider.Marker />
    </Slider.MarkerGroup>
  </Slider.Control>
</Slider.Root>
```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `size` | 'md' | `'sm' | 'md' | 'lg'` |
| `variant` | 'outline' | `'outline'` |
| `orientation` | \horizontal\ | `'horizontal' | 'vertical'`<br/>The orientation of the slider |
| `max` | 100 | `number`<br/>The maximum value of the slider |
| `min` | 0 | `number`<br/>The minimum value of the slider |
| `minStepsBetweenThumbs` | 0 | `number`<br/>The minimum permitted steps between multiple thumbs.

`minStepsBetweenThumbs` * `step` should reflect the gap between the thumbs.

- `step: 1` and `minStepsBetweenThumbs: 10` => gap is `10`
- `step: 10` and `minStepsBetweenThumbs: 2` => gap is `20` |
| `origin` | \start\ | `'center' | 'start' | 'end'`<br/>The origin of the slider range. The track is filled from the origin
to the thumb for single values.
- "start": Useful when the value represents an absolute value
- "center": Useful when the value represents an offset (relative)
- "end": Useful when the value represents an offset from the end |
| `step` | 1 | `number`<br/>The step value of the slider |
| `thumbAlignment` | \contain\ | `'center' | 'contain'`<br/>The alignment of the slider thumb relative to the track
- `center`: the thumb will extend beyond the bounds of the slider track.
- `contain`: the thumb will be contained within the bounds of the track. |
| `aria-label` | - | `string[]`<br/>The aria-label of each slider thumb. Useful for providing an accessible name to the slider |
| `aria-labelledby` | - | `string[]`<br/>The `id` of the elements that labels each slider thumb. Useful for providing an accessible name to the slider |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `defaultValue` | - | `number[]`<br/>The initial value of the slider when rendered.
Use when you don't need to control the value of the slider. |
| `disabled` | - | `boolean`<br/>Whether the slider is disabled |
| `form` | - | `string`<br/>The associate form of the underlying input element. |
| `getAriaValueText` | - | `(details: ValueTextDetails) => string`<br/>Function that returns a human readable value for the slider thumb |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{
  root: string
  thumb: (index: number) => string
  hiddenInput: (index: number) => string
  control: string
  track: string
  range: string
  label: string
  valueText: string
  marker: (index: number) => string
}>`<br/>The ids of the elements in the slider. Useful for composition. |
| `invalid` | - | `boolean`<br/>Whether the slider is invalid |
| `name` | - | `string`<br/>The name associated with each slider thumb (when used in a form) |
| `onFocusChange` | - | `(details: FocusChangeDetails) => void`<br/>Function invoked when the slider's focused index changes |
| `onValueChange` | - | `(details: ValueChangeDetails) => void`<br/>Function invoked when the value of the slider changes |
| `onValueChangeEnd` | - | `(details: ValueChangeDetails) => void`<br/>Function invoked when the slider value change is done |
| `readOnly` | - | `boolean`<br/>Whether the slider is read-only |
| `thumbSize` | - | `{ width: number; height: number }`<br/>The slider thumbs dimensions |
| `value` | - | `number[]`<br/>The controlled value of the slider |

### Marker

| Prop | Default | Type |
| --- | --- | --- |
| `value`* | - | `number` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |

### Thumb

| Prop | Default | Type |
| --- | --- | --- |
| `index`* | - | `number` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `name` | - | `string` |