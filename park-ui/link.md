# Link

A navigation component for creating accessible hyperlinks.

```tsx
import { Link } from '@/components/ui'

export const App = () => {
  return <Link href="https://park-ui.com">Visit Park UI</Link>
}

```

## Installation

Use the Park UI CLI to add the Link component to your project:

```bash
npx @park-ui/cli add link
```

## Usage

```tsx
import { Link } from '@/components/ui'
```

```tsx
<Link href="...">Click here</Link>
```

## Examples

### Variants

Use the `variant` prop to change the visual style of the Link component.

```tsx
import { Stack } from 'styled-system/jsx'
import { Link } from '@/components/ui'

export const App = () => {
  return (
    <Stack gap="4" align="start">
      <Link href="https://park-ui.com" variant="underline">
        Visit Park UI
      </Link>
      <Link href="https://park-ui.com" variant="plain">
        Visit Park UI
      </Link>
    </Stack>
  )
}

```

### Within Text

Integrate links within text content while maintaining readability.

```tsx
import { Link, Text } from '@/components/ui'

export const App = () => {
  return (
    <Text>
      Visit the <Link href="https://park-ui.com">Park UI</Link> website
    </Text>
  )
}

```

### Icon

Add visual indicators for external links to improve user experience.

```tsx
import { ExternalLinkIcon } from 'lucide-react'
import { Link } from '@/components/ui'

export const App = () => {
  return (
    <Link href="https://park-ui.com">
      Visit Park UI <ExternalLinkIcon />
    </Link>
  )
}

```

### Routing Library

Use the `asChild` prop to compose Link with framework-specific routing components like Next.js Link.

```tsx
import NextLink from 'next/link'
import { Link } from '@/components/ui'

export const App = () => {
  return (
    <Link asChild>
      <NextLink href="/about">Click here</NextLink>
    </Link>
  )
}
```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'underline' | `'underline' | 'plain'` |