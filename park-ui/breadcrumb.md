# Breadcrumb

A navigation component showing the user's location within a site hierarchy.

```tsx
import { Breadcrumb } from '@/components/ui'

export const App = () => {
  return (
    <Breadcrumb.Root>
      <Breadcrumb.List>
        <Breadcrumb.Item>
          <Breadcrumb.Link href="#">Docs</Breadcrumb.Link>
        </Breadcrumb.Item>
        <Breadcrumb.Separator />
        <Breadcrumb.Item>
          <Breadcrumb.Link href="#">Components</Breadcrumb.Link>
        </Breadcrumb.Item>
        <Breadcrumb.Separator />
        <Breadcrumb.Item>Breadcrumbs</Breadcrumb.Item>
      </Breadcrumb.List>
    </Breadcrumb.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Breadcrumb component to your project:

```bash
npx @park-ui/cli add breadcrumb
```

## Usage

```tsx
import { Breadcrumb } from '@/components/ui'
```

```tsx
<Breadcrumb.Root>
  <Breadcrumb.List>
    <Breadcrumb.Item>
      <Breadcrumb.Link />
    </Breadcrumb.Item>
    <Breadcrumb.Separator />
  </Breadcrumb.List>
</Breadcrumb.Root>
```

:::info

If you prefer a closed component composition, check out the [snippet below](#closed-component).

:::


## Examples

### Sizes

Use the `size` prop to change the size of the breadcrumb component

```tsx
import { Stack } from 'styled-system/jsx'
import { Breadcrumb } from '@/components/ui'

export const App = () => {
  const sizes = ['xs', 'sm', 'md', 'lg'] as const
  return (
    <Stack gap="4">
      {sizes.map((size) => (
        <Breadcrumb.Root key={size} size={size}>
          <Breadcrumb.List>
            <Breadcrumb.Item>
              <Breadcrumb.Link href="#">Docs</Breadcrumb.Link>
            </Breadcrumb.Item>
            <Breadcrumb.Separator />
            <Breadcrumb.Item>
              <Breadcrumb.Link href="#">Components</Breadcrumb.Link>
            </Breadcrumb.Item>
            <Breadcrumb.Separator />
            <Breadcrumb.Item>Breadcrumbs</Breadcrumb.Item>
          </Breadcrumb.List>
        </Breadcrumb.Root>
      ))}
    </Stack>
  )
}

```

### Variants

Use the `variant` prop to change the variant of the breadcrumb component.

```tsx
import { Stack } from 'styled-system/jsx'
import { Breadcrumb } from '@/components/ui'

export const App = () => {
  const variants = ['plain', 'underline'] as const
  return (
    <Stack gap="4">
      {variants.map((variant) => (
        <Breadcrumb.Root key={variant} variant={variant}>
          <Breadcrumb.List>
            <Breadcrumb.Item>
              <Breadcrumb.Link href="#">Docs</Breadcrumb.Link>
            </Breadcrumb.Item>
            <Breadcrumb.Separator />
            <Breadcrumb.Item>
              <Breadcrumb.Link href="#">Components</Breadcrumb.Link>
            </Breadcrumb.Item>
            <Breadcrumb.Separator />
            <Breadcrumb.Item>Breadcrumbs</Breadcrumb.Item>
          </Breadcrumb.List>
        </Breadcrumb.Root>
      ))}
    </Stack>
  )
}

```

### Seperator

Use the `Breadcrumb.Separator` component to change the separator between breadcrumb items.

```tsx
import { DotIcon } from 'lucide-react'
import { Breadcrumb } from '@/components/ui'

export const App = () => {
  return (
    <Breadcrumb.Root>
      <Breadcrumb.List>
        <Breadcrumb.Item>
          <Breadcrumb.Link href="#">Docs</Breadcrumb.Link>
        </Breadcrumb.Item>
        <Breadcrumb.Separator>/</Breadcrumb.Separator>
        <Breadcrumb.Item>
          <Breadcrumb.Link href="#">Components</Breadcrumb.Link>
        </Breadcrumb.Item>
        <Breadcrumb.Separator>
          <DotIcon />
        </Breadcrumb.Separator>
        <Breadcrumb.Item>Breadcrumbs</Breadcrumb.Item>
      </Breadcrumb.List>
    </Breadcrumb.Root>
  )
}

```

### Interactive

Keep the last breadcrumb interactive.

```tsx
import { Breadcrumb } from '@/components/ui'

export const App = () => {
  return (
    <Breadcrumb.Root variant="underline">
      <Breadcrumb.List>
        <Breadcrumb.Item>
          <Breadcrumb.Link href="#">Docs</Breadcrumb.Link>
        </Breadcrumb.Item>
        <Breadcrumb.Separator />
        <Breadcrumb.Item>
          <Breadcrumb.Link href="#">Components</Breadcrumb.Link>
        </Breadcrumb.Item>
        <Breadcrumb.Separator />
        <Breadcrumb.Link href="#" aria-current="page">
          Breadmcrumbs
        </Breadcrumb.Link>
      </Breadcrumb.List>
    </Breadcrumb.Root>
  )
}

```

### Icon

Add a custom icon to the breadcrumb by rendering it within `Breadcrumb.Link`

```tsx
import { ComponentIcon, FileIcon } from 'lucide-react'
import { Breadcrumb } from '@/components/ui'

export const App = () => {
  return (
    <Breadcrumb.Root>
      <Breadcrumb.List>
        <Breadcrumb.Item>
          <Breadcrumb.Link href="#">
            <FileIcon />
            Docs
          </Breadcrumb.Link>
        </Breadcrumb.Item>
        <Breadcrumb.Separator />
        <Breadcrumb.Item>
          <Breadcrumb.Link href="#">
            <ComponentIcon />
            Components
          </Breadcrumb.Link>
        </Breadcrumb.Item>
        <Breadcrumb.Separator />
        <Breadcrumb.Item>Breadcrumbs</Breadcrumb.Item>
      </Breadcrumb.List>
    </Breadcrumb.Root>
  )
}

```

### Ellipsis

Render the `Breadcrumb.Ellipsis` component to show an ellipsis after a breadcrumb item

```tsx
import { Breadcrumb } from '@/components/ui'

export const App = () => {
  return (
    <Breadcrumb.Root>
      <Breadcrumb.List>
        <Breadcrumb.Item>
          <Breadcrumb.Link href="#">Docs</Breadcrumb.Link>
        </Breadcrumb.Item>
        <Breadcrumb.Separator />
        <Breadcrumb.Item>
          <Breadcrumb.Link href="#">Components</Breadcrumb.Link>
        </Breadcrumb.Item>
        <Breadcrumb.Separator />
        <Breadcrumb.Ellipsis />
        <Breadcrumb.Separator />
        <Breadcrumb.Item>Breadcrumbs</Breadcrumb.Item>
      </Breadcrumb.List>
    </Breadcrumb.Root>
  )
}

```

### Menu

As an alternative, consider adding a `Menu` component to display the condensed links in a dropdown list:

```tsx
import { Portal } from '@ark-ui/react/portal'
import { EllipsisIcon } from 'lucide-react'
import { Breadcrumb, IconButton, Menu } from '@/components/ui'

export const App = () => {
  return (
    <Breadcrumb.Root>
      <Breadcrumb.List>
        <Breadcrumb.Item>
          <Breadcrumb.Link href="#">Docs</Breadcrumb.Link>
        </Breadcrumb.Item>
        <Breadcrumb.Separator />
        <Breadcrumb.Item>
          <Breadcrumb.Link href="#">Components</Breadcrumb.Link>
        </Breadcrumb.Item>
        <Breadcrumb.Separator />
        <Breadcrumb.Item>
          <BreadcrumbMenu
            items={[
              { label: 'Overview', value: 'overview' },
              { label: 'Styling', value: 'Styling' },
              { label: 'Theming', value: 'theming' },
            ]}
          >
            <IconButton size="xs" variant="plain" h="1lh" colorPalette="gray">
              <EllipsisIcon />
            </IconButton>
          </BreadcrumbMenu>
        </Breadcrumb.Item>
        <Breadcrumb.Separator />
        <Breadcrumb.Item>Breadcrumb</Breadcrumb.Item>
      </Breadcrumb.List>
    </Breadcrumb.Root>
  )
}

interface BreadcrumbMenuItemProps {
  children: React.ReactNode
  items: Array<{ label: string; value: string }>
}

const BreadcrumbMenu = (props: BreadcrumbMenuItemProps) => {
  const { children, items } = props
  return (
    <Menu.Root size="sm">
      <Menu.Trigger asChild>{children}</Menu.Trigger>
      <Portal>
        <Menu.Positioner>
          <Menu.Content>
            {items.map((item) => (
              <Menu.Item key={item.value} value={item.value}>
                {item.label}
              </Menu.Item>
            ))}
          </Menu.Content>
        </Menu.Positioner>
      </Portal>
    </Menu.Root>
  )
}

```

### Routing Library

Use the `asChild` prop to change the underlying breadcrumb link

```tsx
import { Link } from 'next/link'
import { Breadcrumb } from '@/components/ui'

export const App = () => {
  return (
    <Breadcrumb.Root>
      <Breadcrumb.List>
        <Breadcrumb.Item>
          <Breadcrumb.Link asChild>
            <Link href="/docs">Docs</Link>
          </Breadcrumb.Link>
        </Breadcrumb.Item>
        <Breadcrumb.Separator />
      </Breadcrumb.List>
    </Breadcrumb.Root>
  )
}
```

### Closed Component

Here is an example of how to use the `Breadcrumb` component in a closed manner.

```tsx
import { Fragment, forwardRef, type ReactNode } from 'react'
import { Breadcrumb as StyledBreadcrumb } from '@/components/ui'

export interface BreadcrumbProps extends StyledBreadcrumb.RootProps {
  items: Array<{ title: ReactNode; url?: string }>
}

export const Breadcrumb = forwardRef<HTMLDivElement, BreadcrumbProps>(
  function BreadcrumbRoot(props, ref) {
    const { items, ...rootProps } = props

    return (
      <StyledBreadcrumb.Root ref={ref} {...rootProps}>
        <StyledBreadcrumb.List>
          {items.map((item, index) => {
            const last = index === items.length - 1

            return last ? (
              <StyledBreadcrumb.Item key={index}>{item.title}</StyledBreadcrumb.Item>
            ) : (
              <Fragment key={index}>
                <StyledBreadcrumb.Item>
                  {item.url ? (
                    <StyledBreadcrumb.Link href={item.url}>{item.title}</StyledBreadcrumb.Link>
                  ) : (
                    item.title
                  )}
                </StyledBreadcrumb.Item>
                <StyledBreadcrumb.Separator />
              </Fragment>
            )
          })}
        </StyledBreadcrumb.List>
      </StyledBreadcrumb.Root>
    )
  },
)

```

and use it like this:

```tsx
<Breadcrumb items={[ { title: 'Docs', url: '/docs' }]} />
```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'plain' | `'underline' | 'plain'` |
| `size` | 'md' | `'xs' | 'sm' | 'md' | 'lg'` |