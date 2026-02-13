# Group

A layout component for grouping related elements visually.

```tsx
import { Button, Group } from '@/components/ui'

export const App = () => {
  return (
    <Group>
      <Button variant="outline">First</Button>
      <Button variant="outline">Second</Button>
      <Button variant="outline">Third</Button>
    </Group>
  )
}

```

## Installation

Use the Park UI CLI to add the Group component to your project:

```bash
npx @park-ui/cli add group
```

## Usage

```tsx
import { Group } from '@/components/ui'
```

```tsx
<Group>
  <div />
  <div />
</Group>
```

## Examples

### Attached

Use the `attached` prop to attach the children together.

```tsx
import { Stack } from 'styled-system/jsx'
import { Badge, Button, Group } from '@/components/ui'

export const App = () => {
  return (
    <Stack gap="6">
      <Group attached>
        <Button variant="outline">Item 1</Button>
        <Button variant="outline">Item 2</Button>
      </Group>
      <Group attached>
        <Badge variant="solid">Commit status</Badge>
        <Badge variant="surface">90+</Badge>
      </Group>
    </Stack>
  )
}

```

### Grow

Use the `grow` prop to make the children grow to fill the available space.

```tsx
import { Button, Group } from '@/components/ui'

export const App = () => {
  return (
    <Group grow>
      <Button variant="outline">First</Button>
      <Button variant="outline">Second</Button>
      <Button variant="outline">Third</Button>
    </Group>
  )
}

```

### Vertical

Use the `orientation` prop to change the orientation of the group.

```tsx
import { Button, Group } from '@/components/ui'

export const App = () => {
  return (
    <Group orientation="vertical" attached>
      <Button variant="outline">First</Button>
      <Button variant="outline">Second</Button>
      <Button variant="outline">Third</Button>
    </Group>
  )
}

```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `orientation` | 'horizontal' | `'horizontal' | 'vertical'` |
| `attached` | - | `boolean` |
| `grow` | - | `boolean` |