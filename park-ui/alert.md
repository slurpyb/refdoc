# Alert

A component for displaying important notifications and feedback messages.

```tsx
import { Alert } from '@/components/ui'

export const App = () => {
  return (
    <Alert.Root>
      <Alert.Indicator />
      <Alert.Title>This is a title</Alert.Title>
    </Alert.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Alert component to your project:

```bash
npx @park-ui/cli add alert
```

## Usage

```tsx
import { Alert } from '@/components/ui'
```

```tsx
<Alert.Root>
  <Alert.Indicator />
  <Alert.Content>
    <Alert.Title />
    <Alert.Description />
  </Alert.Content>
</Alert.Root>
```

## Examples

### Description

Render the `Alert.Description` component to provide additional context to the alert.

```tsx
import { Alert } from '@/components/ui'

export const App = () => {
  return (
    <Alert.Root>
      <Alert.Indicator />
      <Alert.Content>
        <Alert.Title>This is a title</Alert.Title>
        <Alert.Description>This is a description</Alert.Description>
      </Alert.Content>
    </Alert.Root>
  )
}

```

### Status

Change the status of the alerts by passing the `status` prop. This affects the color scheme and icon used.

```tsx
import { Stack } from 'styled-system/jsx'
import { Alert } from '@/components/ui'

export const App = () => {
  const statuses = ['neutral', 'info', 'warning', 'error', 'success'] as const

  return (
    <Stack gap="4">
      {statuses.map((status) => (
        <Alert.Root key={status} status={status}>
          <Alert.Indicator />
          <Alert.Content>
            <Alert.Title>This is a title</Alert.Title>
            <Alert.Description>This is a description</Alert.Description>
          </Alert.Content>
        </Alert.Root>
      ))}
    </Stack>
  )
}

```

### Variants

Use the `variant` prop to change the visual style of the alert.

```tsx
import { Stack } from 'styled-system/jsx'
import { Alert } from '@/components/ui'

export const App = () => {
  const variants = ['solid', 'surface', 'subtle', 'outline'] as const

  return (
    <Stack gap="4">
      {variants.map((variant) => (
        <Alert.Root key={variant} variant={variant}>
          <Alert.Indicator />
          <Alert.Content>
            <Alert.Title>This is a title</Alert.Title>
            <Alert.Description>This is a description</Alert.Description>
          </Alert.Content>
        </Alert.Root>
      ))}
    </Stack>
  )
}

```

### Sizes

Use the `size` prop to change the size of the alert.

```tsx
import { Stack } from 'styled-system/jsx'
import { Alert } from '@/components/ui'

export const App = () => {
  const sizes = ['md', 'lg'] as const

  return (
    <Stack gap="4">
      {sizes.map((size) => (
        <Alert.Root key={size} size={size}>
          <Alert.Indicator />
          <Alert.Content>
            <Alert.Title>This is a title</Alert.Title>
            <Alert.Description>This is a description</Alert.Description>
          </Alert.Content>
        </Alert.Root>
      ))}
    </Stack>
  )
}

```

### Closable

Here's an example of how to compose the `Alert` with a close button.

```tsx
import { Alert, CloseButton } from '@/components/ui'

export const App = () => {
  return (
    <Alert.Root>
      <Alert.Indicator />
      <Alert.Content>
        <Alert.Title>This is a title</Alert.Title>
        <Alert.Description>This is a description</Alert.Description>
      </Alert.Content>
      <CloseButton pos="relative" top="-2" insetEnd="-2" colorPalette="blue" size="sm" />
    </Alert.Root>
  )
}

```

### Closed Component

Here's an example of a closed alert that can be opened with a button.

```tsx
import { forwardRef, type ReactElement, type ReactNode } from 'react'
import { Alert as StyledAlert } from '@/components/ui'

export interface AlertProps extends Omit<StyledAlert.RootProps, 'title'> {
  startElement?: ReactNode
  endElement?: ReactNode
  title?: ReactNode
  icon?: ReactElement
}

export const Alert = forwardRef<HTMLDivElement, AlertProps>(function Alert(props, ref) {
  const { title, children, icon, startElement, endElement, ...rest } = props
  return (
    <StyledAlert.Root ref={ref} {...rest}>
      {startElement || <StyledAlert.Indicator>{icon}</StyledAlert.Indicator>}
      {children ? (
        <StyledAlert.Content>
          <StyledAlert.Title>{title}</StyledAlert.Title>
          <StyledAlert.Description>{children}</StyledAlert.Description>
        </StyledAlert.Content>
      ) : (
        <StyledAlert.Title flex="1">{title}</StyledAlert.Title>
      )}
      {endElement}
    </StyledAlert.Root>
  )
})

```


## Props

| Prop | Default | Type |
| --- | --- | --- |
| `size` | 'md' | `'md' | 'lg'` |
| `variant` | 'subtle' | `'solid' | 'surface' | 'subtle' | 'outline'` |
| `status` | 'info' | `'info' | 'warning' | 'success' | 'error' | 'neutral'` |