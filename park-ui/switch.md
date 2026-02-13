# Switch

A form input component for toggling between on and off states.

```tsx
import { Switch } from '@/components/ui'

export const App = () => {
  return (
    <Switch.Root defaultChecked>
      <Switch.Control>
        <Switch.Thumb />
      </Switch.Control>
      <Switch.Label>Label</Switch.Label>
      <Switch.HiddenInput />
    </Switch.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Switch component to your project:

```bash
npx @park-ui/cli add switch
```

## Usage

```tsx
import { Switch } from '@/components/ui'
```

```tsx
<Switch.Root>
  <Switch.HiddenInput />
  <Switch.Control>
    <Switch.Thumb />
  </Switch.Control>
  <Switch.Label />
</Switch.Root>
```

## Shortcuts

The `Switch` component also provides a set of shortcuts for common use cases.

### SwitchControl

The `Switch.Control` renders the `Switch.Thumb` within it by default.

This works:

```tsx
<Switch.Control>
  <Switch.Thumb />
</Switch.Control>
```

This might be more concise, if you don't need to customize the thumb:

```tsx
<Switch.Control />
```

## Examples

### Sizes

Use the `size` prop to change the size of the switch.

```tsx
import { Wrap } from 'styled-system/jsx'
import { Switch } from '@/components/ui'

export const App = () => {
  const sizes = ['xs', 'sm', 'md', 'lg'] as const

  return (
    <Wrap gap="4">
      {sizes.map((size) => (
        <Switch.Root key={size} size={size}>
          <Switch.HiddenInput />
          <Switch.Control />
          <Switch.Label />
        </Switch.Root>
      ))}
    </Wrap>
  )
}

```

### Controlled

Use the `checked` and `onCheckedChange` prop to control the state of the switch.

```tsx
'use client'
import { useState } from 'react'
import { Switch } from '@/components/ui'

export const App = () => {
  const [checked, setChecked] = useState(false)
  return (
    <Switch.Root checked={checked} onCheckedChange={(e) => setChecked(e.checked)}>
      <Switch.Control>
        <Switch.Thumb />
      </Switch.Control>
      <Switch.Label>Label</Switch.Label>
      <Switch.HiddenInput />
    </Switch.Root>
  )
}

```

### Disabled

Use the `disabled` prop to disable the switch.

```tsx
import { Switch } from '@/components/ui'

export const App = () => {
  return (
    <Switch.Root disabled>
      <Switch.Control>
        <Switch.Thumb />
      </Switch.Control>
      <Switch.Label>Label</Switch.Label>
      <Switch.HiddenInput />
    </Switch.Root>
  )
}

```

### Invalid

Use the `invalid` prop to mark the switch as invalid.

```tsx
import { Switch } from '@/components/ui'

export const App = () => {
  return (
    <Switch.Root invalid>
      <Switch.Control>
        <Switch.Thumb />
      </Switch.Control>
      <Switch.Label>Label</Switch.Label>
      <Switch.HiddenInput />
    </Switch.Root>
  )
}

```

### Tooltip

Wrap the `Switch.Root` with a `Tooltip` to show a tooltip on hover or focus.

```tsx
import { useId } from 'react'
import { Switch, Tooltip } from '@/components/ui'

export const App = () => {
  const id = useId()
  return (
    <Tooltip ids={{ trigger: id }} content="This is a tooltip">
      <Switch.Root ids={{ root: id }}>
        <Switch.HiddenInput />
        <Switch.Control />
        <Switch.Label>Switch with tooltip</Switch.Label>
      </Switch.Root>
    </Tooltip>
  )
}

```

### Track Indicator

Use the `Switch.Indicator` component to display different indicators based on the checked state.

```tsx
import { MoonIcon, SunIcon } from 'lucide-react'
import { Icon, Switch } from '@/components/ui'

export const App = () => {
  return (
    <Switch.Root size="lg">
      <Switch.HiddenInput />
      <Switch.Control>
        <Switch.Thumb />
        <Switch.Indicator
          fallback={
            <Icon color="red.9">
              <MoonIcon />
            </Icon>
          }
        >
          <Icon color="blue.9">
            <SunIcon />
          </Icon>
        </Switch.Indicator>
      </Switch.Control>
      <Switch.Label>Label</Switch.Label>
    </Switch.Root>
  )
}

```

### Thumb Indicator

Use the `Switch.ThumbIndicator` component to add an icon to the switch thumb.

```tsx
import { CheckIcon, XIcon } from 'lucide-react'
import { Switch } from '@/components/ui'

export const App = () => {
  return (
    <Switch.Root>
      <Switch.HiddenInput />
      <Switch.Control>
        <Switch.Thumb>
          <Switch.ThumbIndicator fallback={<XIcon />}>
            <CheckIcon />
          </Switch.ThumbIndicator>
        </Switch.Thumb>
      </Switch.Control>
      <Switch.Label>Label</Switch.Label>
    </Switch.Root>
  )
}

```

### Closed Component

Here's how to setup the switch for a closed component composition.

```tsx
import { forwardRef, type InputHTMLAttributes, type ReactNode, type RefObject } from 'react'
import { Switch as ParkSwitch } from '@/components/ui'

export interface SwitchProps extends ParkSwitch.RootProps {
  inputProps?: InputHTMLAttributes<HTMLInputElement>
  rootRef?: RefObject<HTMLLabelElement | null>
  trackLabel?: { on: ReactNode; off: ReactNode }
  thumbLabel?: { on: ReactNode; off: ReactNode }
}

export const Switch = forwardRef<HTMLInputElement, SwitchProps>(function Switch(props, ref) {
  const { inputProps, children, rootRef = null, trackLabel, thumbLabel, ...rest } = props

  return (
    <ParkSwitch.Root ref={rootRef} {...rest}>
      <ParkSwitch.HiddenInput ref={ref} {...inputProps} />
      <ParkSwitch.Control>
        <ParkSwitch.Thumb>
          {thumbLabel && (
            <ParkSwitch.ThumbIndicator fallback={thumbLabel?.off}>
              {thumbLabel?.on}
            </ParkSwitch.ThumbIndicator>
          )}
        </ParkSwitch.Thumb>
        {trackLabel && (
          <ParkSwitch.Indicator fallback={trackLabel.off}>{trackLabel.on}</ParkSwitch.Indicator>
        )}
      </ParkSwitch.Control>
      {children != null && <ParkSwitch.Label>{children}</ParkSwitch.Label>}
    </ParkSwitch.Root>
  )
})

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'solid' | `'solid'` |
| `size` | 'md' | `'xs' | 'sm' | 'md' | 'lg'` |
| `value` | \on\ | `string | number`<br/>The value of switch input. Useful for form submission. |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `checked` | - | `boolean`<br/>The controlled checked state of the switch |
| `disabled` | - | `boolean`<br/>Whether the switch is disabled. |
| `ids` | - | `Partial<{ root: string; hiddenInput: string; control: string; label: string; thumb: string }>`<br/>The ids of the elements in the switch. Useful for composition. |
| `invalid` | - | `boolean`<br/>If `true`, the switch is marked as invalid. |
| `label` | - | `string`<br/>Specifies the localized strings that identifies the accessibility elements and their states |
| `name` | - | `string`<br/>The name of the input field in a switch
(Useful for form submission). |
| `onCheckedChange` | - | `(details: CheckedChangeDetails) => void`<br/>Function to call when the switch is clicked. |
| `readOnly` | - | `boolean`<br/>Whether the switch is read-only |
| `required` | - | `boolean`<br/>If `true`, the switch input is marked as required, |