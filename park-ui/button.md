# Button

A clickable component for triggering actions and user interactions.

```tsx
import { Button } from '@/components/ui'

export const App = () => {
  return <Button>Park UI</Button>
}

```

## Installation

Use the Park UI CLI to add the Button component to your project:

```bash
npx @park-ui/cli add button
```

## Usage

```tsx
import { Button } from '@/components/ui'
```

```tsx
<Button>Click me</Button>
```

## Examples

### Sizes

Use the `size` prop to change the size of the button.

```tsx
import { CircleDotIcon } from 'lucide-react'
import { Wrap } from 'styled-system/jsx'
import { Button } from '@/components/ui'

export const App = () => {
  const sizes = ['xs', 'sm', 'md', 'lg', 'xl', '2xl'] as const

  return (
    <Wrap gap="4">
      {sizes.map((size) => (
        <Button key={size} size={size}>
          Button <CircleDotIcon />
        </Button>
      ))}
    </Wrap>
  )
}

```

### Variants

Use the `variant` prop to change the appearance of the button.

```tsx
import { Wrap } from 'styled-system/jsx'
import { Button } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <Button variant="solid">Solid</Button>
      <Button variant="surface">Surface</Button>
      <Button variant="subtle">Subtle</Button>
      <Button variant="outline">Outline</Button>
      <Button variant="plain">Plain</Button>
    </Wrap>
  )
}

```

### Icon

Use icons within a button

```tsx
import { PhoneIcon, SendIcon } from 'lucide-react'
import { Wrap } from 'styled-system/jsx'
import { Button } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <Button>
        <SendIcon />
        Send
      </Button>
      <Button variant="outline">
        Call us <PhoneIcon />
      </Button>
    </Wrap>
  )
}

```

### Colors

Use the `colorPalette` prop to change the appearance of the button.

```tsx
import { Wrap } from 'styled-system/jsx'
import { Button } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <Button colorPalette="blue">Button</Button>
      <Button colorPalette="green">Button</Button>
      <Button colorPalette="amber">Button</Button>
      <Button colorPalette="red">Button</Button>
    </Wrap>
  )
}

```

### Disabled

Use the `disabled` prop to disable the button.

```tsx
import { Button } from '@/components/ui'

export const App = () => {
  return <Button disabled>Park UI</Button>
}

```  

### Loading

Pass the `loading` and `loadingText` props to the button to show a loading spinner and add a loading text.

```tsx
import { Wrap } from 'styled-system/jsx'
import { Button } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <Button loading>Click me</Button>
      <Button loading loadingText="Saving...">
        Click me
      </Button>
    </Wrap>
  )
}

```

### Button Group

Use the `ButtonGroup` component to group buttons together. This component allows you pass common recipe properties to inner buttons.

```tsx
import { Button, ButtonGroup } from '@/components/ui'

export const App = () => {
  return (
    <ButtonGroup variant="outline">
      <Button>Save</Button>
      <Button>Cancel</Button>
    </ButtonGroup>
  )
}

```

To create an attached button group, pass the `attached` prop to the `ButtonGroup` component.

```tsx
import { ChevronDownIcon } from 'lucide-react'
import { Button, ButtonGroup, IconButton } from '@/components/ui'

export const App = () => {
  return (
    <ButtonGroup variant="outline" attached>
      <Button>Button</Button>
      <IconButton>
        <ChevronDownIcon />
      </IconButton>
    </ButtonGroup>
  )
}

```

### As Link

Use the `asChild` prop to render a button as a link.

```tsx
import { Button } from '@/components/ui'

export const App = () => {
  return (
    <Button asChild>
      <a href="https://park-ui.com" target="_blank" rel="noopener">
        Park UI
      </a>
    </Button>
  )
}

```

### Ref

Here's how to access the underlying element reference

```tsx
'use client'
import { useRef } from 'react'
import { Button } from '@/components/ui'

export const App = () => {
  const ref = useRef<HTMLButtonElement>(null)
  return <Button ref={ref}>Click me</Button>
}

```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'solid' | `'solid' | 'surface' | 'subtle' | 'outline' | 'plain'` |
| `size` | 'md' | `'2xs' | 'xs' | 'sm' | 'md' | 'lg' | 'xl' | '2xl'` |