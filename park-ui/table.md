# Table

A component for displaying data in rows and columns.

```tsx
import { Table } from '@/components/ui'

export const App = () => {
  return (
    <Table.Root>
      <Table.Head>
        <Table.Row>
          <Table.Header>Product</Table.Header>
          <Table.Header>Category</Table.Header>
          <Table.Header textAlign="right">Price</Table.Header>
        </Table.Row>
      </Table.Head>
      <Table.Body>
        {items.map((product) => (
          <Table.Row key={product.id}>
            <Table.Cell>{product.name}</Table.Cell>
            <Table.Cell>{product.category}</Table.Cell>
            <Table.Cell textAlign="right">{product.price}</Table.Cell>
          </Table.Row>
        ))}
      </Table.Body>
      <Table.Foot>
        <Table.Row>
          <Table.Cell colSpan={2}>Totals</Table.Cell>
          <Table.Cell textAlign="right">$2,199.96</Table.Cell>
        </Table.Row>
      </Table.Foot>
    </Table.Root>
  )
}

const items = [
  { id: 1, name: 'Laptop', category: 'Electronics', price: 999.99 },
  { id: 2, name: 'Coffee Maker', category: 'Home Appliances', price: 49.99 },
  { id: 3, name: 'Desk Chair', category: 'Furniture', price: 150.0 },
  { id: 4, name: 'Smartphone', category: 'Electronics', price: 799.99 },
  { id: 5, name: 'Headphones', category: 'Accessories', price: 199.99 },
]

```

## Installation

Use the Park UI CLI to add the Table component to your project:

```bash
npx @park-ui/cli add table
```

## Usage

```tsx
import { Table } from '@/components/ui'
```

```tsx
<Table.Root>
  <Table.Caption />
  <Table.Head>
    <Table.Row>
      <Table.Header />
    </Table.Row>
  </Table.Head>
  <Table.Body>
  <Table.Row>
    <Table.Cell />
    </Table.Row>
  </Table.Body>
  <Table.Foot>
    <Table.Row>
      <Table.Cell />
    </Table.Row>
  </Table.Foot>
</Table.Root>
```

## Examples

### Variants

Use the `variant` prop to change the appearance of the table.

```tsx
import { Stack } from 'styled-system/jsx'
import { Table } from '@/components/ui'

export const App = () => {
  const variants = ['plain', 'surface'] as const
  return (
    <Stack gap="8">
      {variants.map((variant) => (
        <Table.Root key={variant} variant={variant}>
          <Table.Head>
            <Table.Row>
              <Table.Header>Product</Table.Header>
              <Table.Header>Category</Table.Header>
              <Table.Header textAlign="right">Price</Table.Header>
            </Table.Row>
          </Table.Head>
          <Table.Body>
            {items.map((product) => (
              <Table.Row key={product.id}>
                <Table.Cell>{product.name}</Table.Cell>
                <Table.Cell>{product.category}</Table.Cell>
                <Table.Cell textAlign="right">{product.price}</Table.Cell>
              </Table.Row>
            ))}
          </Table.Body>
          <Table.Foot>
            <Table.Row>
              <Table.Cell colSpan={2}>Totals</Table.Cell>
              <Table.Cell textAlign="right">$2,199.96</Table.Cell>
            </Table.Row>
          </Table.Foot>
        </Table.Root>
      ))}
    </Stack>
  )
}

const items = [
  { id: 1, name: 'Laptop', category: 'Electronics', price: 999.99 },
  { id: 2, name: 'Coffee Maker', category: 'Home Appliances', price: 49.99 },
  { id: 3, name: 'Desk Chair', category: 'Furniture', price: 150.0 },
  { id: 4, name: 'Smartphone', category: 'Electronics', price: 799.99 },
  { id: 5, name: 'Headphones', category: 'Accessories', price: 199.99 },
]

```

### Striped

Use the `striped` prop to add zebra-stripes to the table.

```tsx
import { Table } from '@/components/ui'

export const App = () => {
  return (
    <Table.Root striped>
      <Table.Head>
        <Table.Row>
          <Table.Header>Product</Table.Header>
          <Table.Header>Category</Table.Header>
          <Table.Header textAlign="right">Price</Table.Header>
        </Table.Row>
      </Table.Head>
      <Table.Body>
        {items.map((product) => (
          <Table.Row key={product.id}>
            <Table.Cell>{product.name}</Table.Cell>
            <Table.Cell>{product.category}</Table.Cell>
            <Table.Cell textAlign="right">{product.price}</Table.Cell>
          </Table.Row>
        ))}
      </Table.Body>
    </Table.Root>
  )
}

const items = [
  { id: 1, name: 'Laptop', category: 'Electronics', price: 999.99 },
  { id: 2, name: 'Coffee Maker', category: 'Home Appliances', price: 49.99 },
  { id: 3, name: 'Desk Chair', category: 'Furniture', price: 150.0 },
  { id: 4, name: 'Smartphone', category: 'Electronics', price: 799.99 },
  { id: 5, name: 'Headphones', category: 'Accessories', price: 199.99 },
]

```

### Column Border

Use the `columnBorder` prop to add borders between columns.

```tsx
import { Table } from '@/components/ui'

export const App = () => {
  return (
    <Table.Root columnBorder>
      <Table.Head>
        <Table.Row>
          <Table.Header>Product</Table.Header>
          <Table.Header>Category</Table.Header>
          <Table.Header textAlign="right">Price</Table.Header>
        </Table.Row>
      </Table.Head>
      <Table.Body>
        {items.map((product) => (
          <Table.Row key={product.id}>
            <Table.Cell>{product.name}</Table.Cell>
            <Table.Cell>{product.category}</Table.Cell>
            <Table.Cell textAlign="right">{product.price}</Table.Cell>
          </Table.Row>
        ))}
      </Table.Body>
    </Table.Root>
  )
}

const items = [
  { id: 1, name: 'Laptop', category: 'Electronics', price: 999.99 },
  { id: 2, name: 'Coffee Maker', category: 'Home Appliances', price: 49.99 },
  { id: 3, name: 'Desk Chair', category: 'Furniture', price: 150.0 },
  { id: 4, name: 'Smartphone', category: 'Electronics', price: 799.99 },
  { id: 5, name: 'Headphones', category: 'Accessories', price: 199.99 },
]

```

### Horizontal Scroll

Compose the `Table` component within a `ScrollArea` component to enable horizontal scrolling.

```tsx
import { ScrollArea, Table } from '@/components/ui'

export const App = () => {
  return (
    <ScrollArea.Root scrollbar="visible" size="sm" borderWidth="1px" borderRadius="l3">
      <ScrollArea.Viewport>
        <ScrollArea.Content>
          <Table.Root>
            <Table.Head>
              <Table.Row>
                <Table.Header minW="xs">Product</Table.Header>
                <Table.Header minW="xs">Category</Table.Header>
                <Table.Header minW="xs" textAlign="right">
                  Price
                </Table.Header>
              </Table.Row>
            </Table.Head>
            <Table.Body>
              {items.map((product) => (
                <Table.Row key={product.id}>
                  <Table.Cell>{product.name}</Table.Cell>
                  <Table.Cell>{product.category}</Table.Cell>
                  <Table.Cell textAlign="right">{product.price}</Table.Cell>
                </Table.Row>
              ))}
            </Table.Body>
          </Table.Root>
        </ScrollArea.Content>
      </ScrollArea.Viewport>
      <ScrollArea.Scrollbar orientation="vertical" />
      <ScrollArea.Scrollbar orientation="horizontal" />
      <ScrollArea.Corner />
    </ScrollArea.Root>
  )
}

const items = [
  { id: 1, name: 'Laptop', category: 'Electronics', price: 999.99 },
  { id: 2, name: 'Coffee Maker', category: 'Home Appliances', price: 49.99 },
  { id: 3, name: 'Desk Chair', category: 'Furniture', price: 150.0 },
  { id: 4, name: 'Smartphone', category: 'Electronics', price: 799.99 },
  { id: 5, name: 'Headphones', category: 'Accessories', price: 199.99 },
]

```

### Sticky Header

Use the `stickyHeader` prop to make the table header sticky.

```tsx
import { ScrollArea, Table } from '@/components/ui'

export const App = () => {
  return (
    <ScrollArea.Root size="sm" borderRadius="l3" borderWidth="1px" height="72">
      <ScrollArea.Viewport>
        <ScrollArea.Content>
          <Table.Root variant="surface" stickyHeader>
            <Table.Head>
              <Table.Row>
                <Table.Header>Product</Table.Header>
                <Table.Header>Category</Table.Header>
                <Table.Header textAlign="right">Price</Table.Header>
              </Table.Row>
            </Table.Head>
            <Table.Body>
              {items.map((product) => (
                <Table.Row key={product.id}>
                  <Table.Cell>{product.name}</Table.Cell>
                  <Table.Cell>{product.category}</Table.Cell>
                  <Table.Cell textAlign="right">{product.price}</Table.Cell>
                </Table.Row>
              ))}
            </Table.Body>
          </Table.Root>
        </ScrollArea.Content>
      </ScrollArea.Viewport>
      <ScrollArea.Scrollbar>
        <ScrollArea.Thumb />
      </ScrollArea.Scrollbar>
      <ScrollArea.Corner />
    </ScrollArea.Root>
  )
}

const items = [
  { id: 1, name: 'Laptop', category: 'Electronics', price: 999.99 },
  { id: 2, name: 'Coffee Maker', category: 'Home Appliances', price: 49.99 },
  { id: 3, name: 'Desk Chair', category: 'Furniture', price: 150.0 },
  { id: 4, name: 'Smartphone', category: 'Electronics', price: 799.99 },
  { id: 5, name: 'Headphones', category: 'Accessories', price: 199.99 },
  { id: 6, name: 'Monitor', category: 'Electronics', price: 299.99 },
  { id: 7, name: 'Blender', category: 'Home Appliances', price: 89.99 },
  { id: 8, name: 'Bookshelf', category: 'Furniture', price: 120.0 },
  { id: 9, name: 'Tablet', category: 'Electronics', price: 499.99 },
  { id: 10, name: 'Mouse', category: 'Accessories', price: 29.99 },
]

```

### Sticky Column

Here's an example that uses `data-sticky` attributes to make table columns sticky during horizontal scrolling.

```tsx
import { ScrollArea, Table } from '@/components/ui'

export const App = () => {
  return (
    <ScrollArea.Root size="sm" borderRadius="l3" borderWidth="1px" scrollbar="visible">
      <ScrollArea.Viewport>
        <ScrollArea.Content>
          <Table.Root variant="surface" stickyHeader>
            <Table.Head>
              <Table.Row>
                <Table.Header minW="40" data-pinned="left" left="0">
                  Product
                </Table.Header>
                <Table.Header minW="xs">Category</Table.Header>
                <Table.Header minW="xs">Price</Table.Header>
              </Table.Row>
            </Table.Head>
            <Table.Body>
              {items.map((product) => (
                <Table.Row key={product.id}>
                  <Table.Cell data-pinned="left" left="0">
                    {product.name}
                  </Table.Cell>
                  <Table.Cell>{product.category}</Table.Cell>
                  <Table.Cell>{product.price}</Table.Cell>
                </Table.Row>
              ))}
            </Table.Body>
          </Table.Root>
        </ScrollArea.Content>
      </ScrollArea.Viewport>
      <ScrollArea.Scrollbar orientation="horizontal">
        <ScrollArea.Thumb />
      </ScrollArea.Scrollbar>
      <ScrollArea.Corner />
    </ScrollArea.Root>
  )
}

const items = [
  { id: 1, name: 'Laptop', category: 'Electronics', price: 999.99 },
  { id: 2, name: 'Coffee Maker', category: 'Home Appliances', price: 49.99 },
  { id: 3, name: 'Desk Chair', category: 'Furniture', price: 150.0 },
  { id: 4, name: 'Smartphone', category: 'Electronics', price: 799.99 },
  { id: 5, name: 'Headphones', category: 'Accessories', price: 199.99 },
]

```


### Interactive

Use the `interactive` prop to highlight rows on hover.

```tsx
import { Table } from '@/components/ui'

export const App = () => {
  return (
    <Table.Root interactive>
      <Table.Head>
        <Table.Row>
          <Table.Header>Product</Table.Header>
          <Table.Header>Category</Table.Header>
          <Table.Header textAlign="right">Price</Table.Header>
        </Table.Row>
      </Table.Head>
      <Table.Body>
        {items.map((product) => (
          <Table.Row key={product.id}>
            <Table.Cell>{product.name}</Table.Cell>
            <Table.Cell>{product.category}</Table.Cell>
            <Table.Cell textAlign="right">{product.price}</Table.Cell>
          </Table.Row>
        ))}
      </Table.Body>
    </Table.Root>
  )
}

const items = [
  { id: 1, name: 'Laptop', category: 'Electronics', price: 999.99 },
  { id: 2, name: 'Coffee Maker', category: 'Home Appliances', price: 49.99 },
  { id: 3, name: 'Desk Chair', category: 'Furniture', price: 150.0 },
  { id: 4, name: 'Smartphone', category: 'Electronics', price: 799.99 },
  { id: 5, name: 'Headphones', category: 'Accessories', price: 199.99 },
]

```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'plain' | `'surface' | 'plain'` |
| `size` | 'md' | `'md'` |
| `striped` | - | `boolean` |
| `interactive` | - | `boolean` |
| `columnBorder` | - | `boolean` |
| `stickyHeader` | - | `boolean` |