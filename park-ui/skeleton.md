# Skeleton

A placeholder component for showing loading states of content.

```tsx
import { Stack, Wrap } from 'styled-system/jsx'
import { Skeleton, SkeletonCircle } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <SkeletonCircle boxSize="12" />
      <Stack flex="1">
        <Skeleton height="5" />
        <Skeleton height="5" width="80%" />
      </Stack>
    </Wrap>
  )
}

```

## Installation

Use the Park UI CLI to add the Skeleton component to your project:

```bash
npx @park-ui/cli add skeleton
```

## Usage

```tsx
import { Skeleton, SkeletonCircle, SkeletonText } from "@/components/ui"
```

```tsx
<Stack gap="6">
  <HStack>
    <SkeletonCircle boxSize="10" />
    <SkeletonText noOfLines={2} />
  </HStack>
  <Skeleton height="48" />
</Stack>
```

## Examples

### Text

Use the `SkeletonText` component to create a skeleton for text.

```tsx
import { SkeletonText } from '@/components/ui'

export const App = () => {
  return <SkeletonText noOfLines={3} gap="3" />
}

```

### Variants

Use the `variant` prop to change the visual style of the Skeleton.

```tsx
import { Stack } from 'styled-system/jsx'
import { Skeleton, Text } from '@/components/ui'

export const App = () => {
  return (
    <Stack gap="4">
      <Stack gap="1.5">
        <Text textStyle="label">Pulse</Text>
        <Skeleton flex="1" minH="5" variant="pulse" />
      </Stack>
      <Stack gap="1.5">
        <Text textStyle="label">Shine</Text>
        <Skeleton flex="1" minH="5" variant="shine" />
      </Stack>
    </Stack>
  )
}

```

### Feed

Use the `Skeleton` component to create a feed skeleton.

```tsx
import { HStack, Stack } from 'styled-system/jsx'
import { Skeleton, SkeletonCircle, SkeletonText } from '@/components/ui'

export const App = () => {
  return (
    <Stack gap="6">
      <HStack width="full">
        <SkeletonCircle boxSize="10" />
        <SkeletonText noOfLines={2} />
      </HStack>
      <Skeleton height="200px" />
    </Stack>
  )
}

```

### Content Loading

When `loading` is changed to `false`, the Skeleton component will fade in.

```tsx
'use client'
import { useState } from 'react'
import { Stack } from 'styled-system/jsx'
import { Button, Skeleton, Text } from '@/components/ui'

export const App = () => {
  const [loading, setLoading] = useState(true)

  return (
    <Stack align="flex-start" gap="4">
      <Skeleton loading={loading}>
        <Text>Park UI rocks 🚀</Text>
      </Skeleton>
      <Button variant="surface" onClick={() => setLoading((c) => !c)}>
        Toggle
      </Button>
    </Stack>
  )
}

```

### Custom Colors

Use the `--start-color` and `--end-color` CSS variables to change the start and end color of the skeleton.

```tsx
import { Skeleton } from '@/components/ui'

export const App = () => {
  return (
    <Skeleton
      variant="shine"
      width="full"
      height="5"
      css={{
        '--start-color': 'colors.pink.5',
        '--end-color': 'colors.blue.5',
      }}
    />
  )
}

```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `loading` | true | `boolean` |
| `variant` | 'pulse' | `'pulse' | 'shine' | 'none'` |
| `circle` | - | `boolean` |