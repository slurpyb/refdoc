# Pagination

A navigation component for browsing through pages of content.

```tsx
'use client'
import { ChevronLeftIcon, ChevronRightIcon } from 'lucide-react'
import { ButtonGroup, IconButton, Pagination } from '@/components/ui'

export const App = () => {
  return (
    <Pagination.Root count={20} pageSize={2} defaultPage={1}>
      <ButtonGroup variant="outline" size="sm">
        <Pagination.PrevTrigger asChild>
          <IconButton colorPalette="gray">
            <ChevronLeftIcon />
          </IconButton>
        </Pagination.PrevTrigger>
        <Pagination.Items
          render={(page) =>
            page.selected ? (
              <IconButton variant="solid">{page.value}</IconButton>
            ) : (
              <IconButton variant="outline" colorPalette="gray">
                {page.value}
              </IconButton>
            )
          }
        />
        <Pagination.NextTrigger asChild>
          <IconButton colorPalette="gray">
            <ChevronRightIcon />
          </IconButton>
        </Pagination.NextTrigger>
      </ButtonGroup>
    </Pagination.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Pagination component to your project:

```bash
npx @park-ui/cli add pagination
```

## Usage

```tsx
import { Pagination } from '@/components/ui'
```

```tsx
<Pagination.Root>
  <Pagination.PrevTrigger />
  <Pagination.Ellipsis />
  <Pagination.Item />
  <Pagination.PageText />
  <Pagination.NextTrigger />
</Pagination.Root>
```

## Shortcuts

The `Pagination` component also provides a set of shortcuts for common use cases.

### PaginationItems

This component renders the number of pages based on the `count` and `pageSize` props. Rendering this:

```tsx
<Pagination.Items />
```

is shorthand for this:

```tsx
<Pagination.Context>
  {({ pages }) =>
    pages.map((page, index) =>
      page.type === "page" ? (
        <Pagination.Item key={index} {...page} />
      ) : (
        <Pagination.Ellipsis key={index} index={index} />
      ),
    )
  }
</Pagination.Context>
```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `defaultPage` | 1 | `number`<br/>The initial active page when rendered.
Use when you don't need to control the active page of the pagination. |
| `defaultPageSize` | 10 | `number`<br/>The initial number of data items per page when rendered.
Use when you don't need to control the page size of the pagination. |
| `siblingCount` | 1 | `number`<br/>Number of pages to show beside active page |
| `type` | \button\ | `'button' | 'link'`<br/>The type of the trigger element |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `count` | - | `number`<br/>Total number of data items |
| `getPageUrl` | - | `(details: PageUrlDetails) => string`<br/>Function to generate href attributes for pagination links.
Only used when `type` is set to "link". |
| `ids` | - | `Partial<{
  root: string
  ellipsis: (index: number) => string
  prevTrigger: string
  nextTrigger: string
  item: (page: number) => string
}>`<br/>The ids of the elements in the accordion. Useful for composition. |
| `onPageChange` | - | `(details: PageChangeDetails) => void`<br/>Called when the page number is changed |
| `onPageSizeChange` | - | `(details: PageSizeChangeDetails) => void`<br/>Called when the page size is changed |
| `page` | - | `number`<br/>The controlled active page |
| `pageSize` | - | `number`<br/>The controlled number of data items per page |
| `translations` | - | `IntlTranslations`<br/>Specifies the localized strings that identifies the accessibility elements and their states |

### Ellipsis

| Prop | Default | Type |
| --- | --- | --- |
| `index`* | - | `number` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |

### Item

| Prop | Default | Type |
| --- | --- | --- |
| `type`* | - | `'page'` |
| `value`* | - | `number` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |