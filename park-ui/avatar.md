# Avatar

A component for displaying user profile images with fallback support.

```tsx
import { Avatar } from '@/components/ui'

export const App = () => {
  return (
    <Avatar.Root size="lg">
      <Avatar.Image src="https://avatars.githubusercontent.com/u/1846056?v=4" />
      <Avatar.Fallback name="Christian Busch" />
    </Avatar.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Avatar component to your project:

```bash
npx @park-ui/cli add avatar
```

## Usage

```tsx
import { Avatar } from '@/components/ui'
```

```tsx
<Avatar.Root>
  <Avatar.Image src="https://shorturl.at/gaV8r" />
  <Avatar.Fallback name="Christian Busch" />
</Avatar.Root>
```

## Examples

### Sizes

Use the `size` prop to change the size of the avatar.

```tsx
import { Wrap } from 'styled-system/jsx'
import { Avatar } from '@/components/ui'

export const App = () => {
  const sizes = ['xs', 'sm', 'md', 'lg', 'xl', '2xl'] as const

  return (
    <Wrap gap="4">
      {sizes.map((size) => (
        <Avatar.Root size={size} key={size}>
          <Avatar.Fallback name="Christian Busch" />
          <Avatar.Image src="https://avatars.githubusercontent.com/u/1846056?v=4" />
        </Avatar.Root>
      ))}
    </Wrap>
  )
}

```

### Variants

Use the `variant` prop to change the variant of the avatar.

```tsx
import { Wrap } from 'styled-system/jsx'
import { Avatar } from '@/components/ui'

export const App = () => {
  const variants = ['solid', 'surface', 'subtle', 'outline'] as const

  return (
    <Wrap gap="4">
      {variants.map((variant) => (
        <Avatar.Root variant={variant} size="lg" key={variant}>
          <Avatar.Fallback name="Christian Busch" />
        </Avatar.Root>
      ))}
    </Wrap>
  )
}

```

### Shapes

Use the `shape` prop to change the shape of the avatar.

```tsx
import { Wrap } from 'styled-system/jsx'
import { Avatar } from '@/components/ui'

export const App = () => {
  const shapes = ['square', 'rounded', 'full'] as const

  return (
    <Wrap gap="4">
      {shapes.map((shape) => (
        <Avatar.Root size="lg" shape={shape} key={shape}>
          <Avatar.Fallback name="Christian Busch" />
          <Avatar.Image src="https://avatars.githubusercontent.com/u/1846056?v=4" />
        </Avatar.Root>
      ))}
    </Wrap>
  )
}

```

### Fallback

If the image fails to load, the avatar will display the user’s initial. When no name is provided, a generic icon is shown instead.

```tsx
import { Wrap } from 'styled-system/jsx'
import { Avatar } from '@/components/ui'

export const App = () => {
  return (
    <Wrap gap="4">
      <Avatar.Root size="lg">
        <Avatar.Fallback name="Christian Busch" />
        <Avatar.Image src="https://" />
      </Avatar.Root>
      <Avatar.Root size="lg">
        <Avatar.Fallback />
        <Avatar.Image src="https://" />
      </Avatar.Root>
    </Wrap>
  )
}

```

### Colors

Combine the `colorPalette` prop with some custom logic to dynamically change the color of the avatar.

```tsx
import { Wrap } from 'styled-system/jsx'
import { Avatar } from '@/components/ui'

const colorPalette = ['red', 'blue', 'green', 'yellow', 'purple', 'orange'] as const

const pickPalette = (name: string) => {
  const index = name.charCodeAt(0) % colorPalette.length
  return colorPalette[index]
}

export const App = () => {
  return (
    <Wrap gap="4">
      <Avatar.Root size="lg" colorPalette={pickPalette('Shane Nelson')}>
        <Avatar.Fallback name="Shane Nelson" />
      </Avatar.Root>
      <Avatar.Root size="lg" colorPalette={pickPalette('Brook Lesnar')}>
        <Avatar.Fallback name="Brook Lesnar" />
      </Avatar.Root>
      <Avatar.Root size="lg" colorPalette={pickPalette('John Lennon')}>
        <Avatar.Fallback name="John Lennon" />
      </Avatar.Root>
    </Wrap>
  )
}

```

### Ring

Use the `outline` props to add a ring around the avatar.

```tsx
import { Avatar } from '@/components/ui'

export const App = () => {
  return (
    <Avatar.Root
      size="lg"
      outline="2px solid token(colors.colorPalette.solid)"
      outlineOffset="0.125em"
    >
      <Avatar.Image src="https://avatars.githubusercontent.com/u/1846056?v=4" />
      <Avatar.Fallback name="Christian Busch" />
    </Avatar.Root>
  )
}

```

### Group

The `Group` component lets you display multiple avatars together. Use the `stacking` prop to control the order in which avatars overlap.

```tsx
import { Stack } from 'styled-system/jsx'
import { Avatar, Group } from '@/components/ui'

export const App = () => {
  return (
    <Stack gap="6">
      <Group gap="0" spaceX="-3">
        {users.map((user) => (
          <Avatar.Root key={user.name} size="lg" borderWidth="2px" borderColor="gray.surface.bg">
            <Avatar.Fallback name={user.name} />
            <Avatar.Image src={user.src} />
          </Avatar.Root>
        ))}
        <Avatar.Root size="lg" bg="colorPalette.3">
          <Avatar.Fallback>+3</Avatar.Fallback>
        </Avatar.Root>
      </Group>

      <Group gap="0" spaceX="-3">
        {users.map((user, index) => (
          <Avatar.Root
            key={user.name}
            size="lg"
            borderWidth="2px"
            borderColor="gray.surface.bg"
            style={{ zIndex: users.length - index }}
          >
            <Avatar.Fallback name={user.name} />
            <Avatar.Image src={user.src} />
          </Avatar.Root>
        ))}
        <Avatar.Root size="lg" bg="colorPalette.3">
          <Avatar.Fallback>+3</Avatar.Fallback>
        </Avatar.Root>
      </Group>

      <Group gap="0" spaceX="1">
        {users.map((user) => (
          <Avatar.Root key={user.name} size="lg">
            <Avatar.Fallback name={user.name} />
            <Avatar.Image src={user.src} />
          </Avatar.Root>
        ))}
        <Avatar.Root size="lg">
          <Avatar.Fallback>+3</Avatar.Fallback>
        </Avatar.Root>
      </Group>
    </Stack>
  )
}

const users = [
  {
    name: 'Christian Schröter',
    src: 'https://avatars.githubusercontent.com/u/1846056?v=4',
  },
  {
    name: 'Segun Adebayo',
    src: 'https://avatars.githubusercontent.com/u/6916170?v=4',
  },
  {
    name: 'Philipp Körner',
    src: 'https://avatars.githubusercontent.com/u/153984143?v=4',
  },
]

```

### Badge

Show a badge on the right corner of the avatar by composing the `Float` and `Circle` components.

```tsx
import { Circle, Float } from 'styled-system/jsx'
import { Avatar } from '@/components/ui'

export const App = () => {
  return (
    <Avatar.Root size="lg">
      <Avatar.Fallback name="Christian Busch" />
      <Float placement="bottom-end" offsetX="1" offsetY="1">
        <Circle bg="colorPalette.solid.bg" size="2" outline="0.2em solid" outlineColor="canvas" />
      </Float>
    </Avatar.Root>
  )
}

```

### Persona

Here's an example of how to use the `Avatar` component to display a user persona.

```tsx
import { Box, HStack } from 'styled-system/jsx'
import { Avatar, Text } from '@/components/ui'

export const App = () => {
  return (
    <HStack gap="4">
      <Avatar.Root size="lg">
        <Avatar.Image src="https://avatars.githubusercontent.com/u/1846056?v=4" />
        <Avatar.Fallback name="Christian Busch" />
      </Avatar.Root>
      <Box>
        <Text fontWeight="medium">Christian Busch</Text>
        <Text color="fg.muted" textStyle="sm">
          christian@park-ui.com
        </Text>
      </Box>
    </HStack>
  )
}

```

### Next.js

Here's an example of how to compose the avatar with Next.js Image.

```tsx
import { getImageProps } from "next/image"
import { Avatar } from "@/components/ui"

export const App = () => {
  const imageProps = getImageProps({
    src: "/image.png",
  })
  return (
    <Avatar.Root>
      <Avatar.Fallback name="Christian Busch" />
      <Avatar.Image {...imageProps} />
    </Avatar.Root>
  )
}
```

### Closed Component

Here's how to setup the avatar for a closed component composition.

```tsx
import { forwardRef, type ImgHTMLAttributes } from 'react'
import { Avatar as StyledAvatar } from '@/components/ui'

type ImageProps = ImgHTMLAttributes<HTMLImageElement>

export interface AvatarProps extends StyledAvatar.RootProps {
  name?: string
  src?: string
  srcSet?: string
  loading?: ImageProps['loading']
  icon?: React.ReactElement
  fallback?: React.ReactNode
}

export const Avatar = forwardRef<HTMLDivElement, AvatarProps>(function Avatar(props, ref) {
  const { name, src, srcSet, loading, icon, fallback, children, ...rest } = props
  return (
    <StyledAvatar.Root ref={ref} {...rest}>
      <StyledAvatar.Fallback name={name}>{fallback || icon}</StyledAvatar.Fallback>
      <StyledAvatar.Image src={src} srcSet={srcSet} loading={loading} />
      {children}
    </StyledAvatar.Root>
  )
})

```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `size` | 'md' | `'full' | '2xs' | 'xs' | 'sm' | 'md' | 'lg' | 'xl' | '2xl'` |
| `variant` | 'subtle' | `'solid' | 'surface' | 'subtle' | 'outline'` |
| `shape` | 'full' | `'full' | 'square' | 'rounded'` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `ids` | - | `Partial<{ root: string; image: string; fallback: string }>`<br/>The ids of the elements in the avatar. Useful for composition. |
| `onStatusChange` | - | `(details: StatusChangeDetails) => void`<br/>Functional called when the image loading status changes. |

### Fallback

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |

### Image

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |