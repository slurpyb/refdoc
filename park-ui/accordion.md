# Accordion

A disclosure component with collapsible sections for organizing content.

```tsx
import { Accordion } from '@/components/ui'

export const App = () => {
  return (
    <Accordion.Root defaultValue={['What is Park UI?']} multiple>
      {faqItems.map((item) => (
        <Accordion.Item key={item.question} value={item.question}>
          <Accordion.ItemTrigger>
            {item.question}
            <Accordion.ItemIndicator />
          </Accordion.ItemTrigger>
          <Accordion.ItemContent>
            <Accordion.ItemBody>{item.answer}</Accordion.ItemBody>
          </Accordion.ItemContent>
        </Accordion.Item>
      ))}
    </Accordion.Root>
  )
}

const faqItems = [
  {
    question: 'What is Park UI?',
    answer: 'A beautiful component library built with Ark UI and Panda CSS.',
  },
  {
    question: 'How do I get started?',
    answer: 'Visit our documentation for installation and usage guides.',
  },
  {
    question: 'Is it free to use?',
    answer: 'Yes! Park UI is completely free and open source.',
  },
]

```

## Installation

Use the Park UI CLI to add the Accordion component to your project:

```bash
npx @park-ui/cli add accordion
```

## Usage

```tsx
import { Accordion } from '@/components/ui'
```

```tsx
<Accordion.Root>
  <Accordion.Item>
    <Accordion.ItemTrigger>
      <Accordion.ItemIndicator />
    </Accordion.ItemTrigger>
    <Accordion.ItemContent />
  </Accordion.Item>
</Accordion.Root>
```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'outline' | `'outline' | 'plain'` |
| `size` | 'md' | `'md'` |
| `collapsible` | false | `boolean`<br/>Whether an accordion item can be closed after it has been expanded. |
| `lazyMount` | false | `boolean`<br/>Whether to enable lazy mounting |
| `multiple` | false | `boolean`<br/>Whether multiple accordion items can be expanded at the same time. |
| `orientation` | \vertical\ | `'horizontal' | 'vertical'`<br/>The orientation of the accordion items. |
| `unmountOnExit` | false | `boolean`<br/>Whether to unmount on exit. |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `defaultValue` | - | `string[]`<br/>The initial value of the expanded accordion items.
Use when you don't need to control the value of the accordion. |
| `disabled` | - | `boolean`<br/>Whether the accordion items are disabled |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{
  root: string
  item: (value: string) => string
  itemContent: (value: string) => string
  itemTrigger: (value: string) => string
}>`<br/>The ids of the elements in the accordion. Useful for composition. |
| `onFocusChange` | - | `(details: FocusChangeDetails) => void`<br/>The callback fired when the focused accordion item changes. |
| `onValueChange` | - | `(details: ValueChangeDetails) => void`<br/>The callback fired when the state of expanded/collapsed accordion items changes. |
| `value` | - | `string[]`<br/>The controlled value of the expanded accordion items. |

### Item

| Prop | Default | Type |
| --- | --- | --- |
| `value`* | - | `string`<br/>The value of the accordion item. |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `disabled` | - | `boolean`<br/>Whether the accordion item is disabled. |