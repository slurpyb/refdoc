# Icon

A component for displaying scalable vector icons.

```tsx
import { HeartIcon } from 'lucide-react'
import { Icon } from '@/components/ui'

export const App = () => {
  return (
    <Icon size="lg" color="colorPalette.solid.bg">
      <HeartIcon />
    </Icon>
  )
}

```

## Installation

Use the Park UI CLI to add the Icon component to your project:

```bash
npx @park-ui/cli add icon
```

## Usage

```tsx
import { Icon } from '@/components/ui'
```

```tsx
<Icon />
```

## Examples

### Icon Library

Integrate with popular icon sets such as [Lucide](https://lucide.dev/)

```tsx
import { RocketIcon } from 'lucide-react'
import { Icon } from '@/components/ui'

export const App = () => {
  return (
    <Icon size="lg" color="colorPalette.solid.bg">
      <RocketIcon />
    </Icon>
  )
}

```

### Sizes

Use the `size` prop to change the size of the icon.

```tsx
import { DiamondIcon } from 'lucide-react'
import { Wrap } from 'styled-system/jsx'
import { Icon } from '@/components/ui'

export const App = () => {
  const sizes = ['xs', 'sm', 'md', 'lg', 'xl'] as const
  return (
    <Wrap gap="4">
      {sizes.map((size) => (
        <Icon key={size} size={size} color="colorPalette.solid.bg">
          <DiamondIcon />
        </Icon>
      ))}
    </Wrap>
  )
}

```

### Custom svg

Render custom SVG icons by passing SVG elements as children to the `Icon` component.

```tsx
import { Icon } from '@/components/ui'

export const App = () => {
  return (
    <Icon size="lg" color="colorPalette.solid.bg">
      <svg viewBox="0 0 32 32">
        <title>Yin and yang</title>
        <g fill="currentColor">
          <path d="M16,11.5a3,3,0,1,0-3-3A3,3,0,0,0,16,11.5Z" />
          <path d="M16.868.044A8.579,8.579,0,0,0,16,0a15.99,15.99,0,0,0-.868,31.956A8.579,8.579,0,0,0,16,32,15.99,15.99,0,0,0,16.868.044ZM16,26.5a3,3,0,1,1,3-3A3,3,0,0,1,16,26.5ZM16,15A8.483,8.483,0,0,0,8.788,27.977,13.986,13.986,0,0,1,16,2a6.5,6.5,0,0,1,0,13Z" />
        </g>
      </svg>
    </Icon>
  )
}

```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `size` | 'md' | `'2xs' | 'xs' | 'sm' | 'md' | 'lg' | 'xl'` |