# Card

A container component for grouping related content and actions.

```tsx
import { Box } from 'styled-system/jsx'
import { Button, Card } from '@/components/ui'

export const App = () => {
  return (
    <Card.Root width={{ base: 'full', md: '50%' }}>
      <Card.Header>
        <Card.Title>Title</Card.Title>
        <Card.Description>Description</Card.Description>
      </Card.Header>
      <Card.Body>
        <Box bg="gray.subtle.bg" minH="48" borderRadius="l2" />
      </Card.Body>
      <Card.Footer>
        <Button variant="outline" colorPalette="gray">
          Secondary
        </Button>
        <Button>Primary</Button>
      </Card.Footer>
    </Card.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Card component to your project:

```bash
npx @park-ui/cli add card
```

## Usage

```tsx
import { Card } from '@/components/ui'
```

```tsx
<Card.Root>
  <Card.Header>
    <Card.Title />
    <Card.Description />
  <Card.Body />
  <Card.Footer />
</Card.Root>
```

## Examples

### Variants

Use the `variant` prop to change the visual style of the Card.

```tsx
import { Box, Grid } from 'styled-system/jsx'
import { Button, Card } from '@/components/ui'

export const App = () => {
  return (
    <Grid gap="6" gridTemplateColumns="repeat(auto-fit, minmax(300px, 1fr))">
      <Card.Root variant="outline">
        <Card.Header>
          <Card.Title>Title</Card.Title>
          <Card.Description>Description</Card.Description>
        </Card.Header>
        <Card.Body>
          <Box bg="gray.subtle.bg" minH="48" borderRadius="l2" />
        </Card.Body>
        <Card.Footer>
          <Button variant="outline" colorPalette="gray">
            Secondary
          </Button>
          <Button>Primary</Button>
        </Card.Footer>
      </Card.Root>
      <Card.Root variant="elevated">
        <Card.Header>
          <Card.Title>Title</Card.Title>
          <Card.Description>Description</Card.Description>
        </Card.Header>
        <Card.Body>
          <Box bg="gray.subtle.bg" minH="48" borderRadius="l2" />
        </Card.Body>
        <Card.Footer>
          <Button variant="outline" colorPalette="gray">
            Secondary
          </Button>
          <Button>Primary</Button>
        </Card.Footer>
      </Card.Root>
      <Card.Root variant="subtle">
        <Card.Header>
          <Card.Title>Title</Card.Title>
          <Card.Description>Description</Card.Description>
        </Card.Header>
        <Card.Body>
          <Box bg="gray.surface.bg" minH="48" borderRadius="l2" />
        </Card.Body>
        <Card.Footer>
          <Button variant="surface" colorPalette="gray">
            Secondary
          </Button>
          <Button>Primary</Button>
        </Card.Footer>
      </Card.Root>
    </Grid>
  )
}

```

### With Image

Use the Card component to display an image.

```tsx
import { Button, Card, Image } from '@/components/ui'

export const App = () => {
  return (
    <Card.Root width={{ base: 'full', md: '50%' }}>
      <Image
        src="https://images.unsplash.com/photo-1555041469-a586c61ea9bc?ixlib=rb-4.0.3&ixid=MnwxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8&auto=format&fit=crop&w=1770&q=80"
        alt="Green double couch with wooden legs"
      />
      <Card.Header>
        <Card.Title>Living room Sofa</Card.Title>
        <Card.Description>
          This sofa is perfect for modern tropical spaces, baroque inspired spaces.
        </Card.Description>
      </Card.Header>
      <Card.Body />
      <Card.Footer>
        <Button variant="outline" colorPalette="gray">
          Add to cart
        </Button>
        <Button variant="solid">Buy now</Button>
      </Card.Footer>
    </Card.Root>
  )
}

```

### Horizontal

Use the Card component to display content horizontally.

```tsx
import { Box, Wrap } from 'styled-system/jsx'
import { Badge, Button, Card, Image } from '@/components/ui'

export const App = () => {
  return (
    <Card.Root flexDirection="row" overflow="hidden">
      <Image
        maxW="52"
        src="https://images.unsplash.com/photo-1667489022797-ab608913feeb?ixlib=rb-4.0.3&ixid=MnwxMjA3fDB8MHxlZGl0b3JpYWwtZmVlZHw5fHx8ZW58MHx8fHw%3D&auto=format&fit=crop&w=800&q=60"
        alt="Caffe Latte"
      />
      <Box>
        <Card.Header>
          <Card.Title>The perfect latte</Card.Title>
          <Card.Description>
            Caffè latte is a coffee beverage of Italian origin made with espresso and steamed milk.
          </Card.Description>
        </Card.Header>
        <Card.Body>
          <Wrap>
            <Badge>Hot</Badge>
            <Badge>Caffeine</Badge>
          </Wrap>
        </Card.Body>
        <Card.Footer justifyContent="start">
          <Button>Buy Latte</Button>
        </Card.Footer>
      </Box>
    </Card.Root>
  )
}

```

### Within Form

Use the Card component within a form to group related fields together.

```tsx
import { GithubIcon, GitlabIcon } from 'lucide-react'
import { Divider, HStack, Stack } from 'styled-system/jsx'
import { Button, Card, Field, Input, Text } from '@/components/ui'

export const App = () => {
  return (
    <Card.Root width={{ base: 'full', md: '50%' }}>
      <Card.Header gap="1">
        <Card.Title>Sign Up</Card.Title>
        <Card.Description>
          Create an account and discover the worlds' best UI component framework.
        </Card.Description>
      </Card.Header>
      <Card.Body>
        <Stack gap="4" width="full">
          <Stack direction="row">
            <Button variant="outline" colorPalette="gray" flex="1">
              <GitlabIcon />
              GitLab
            </Button>
            <Button variant="outline" colorPalette="gray" flex="1">
              <GithubIcon />
              GitHub
            </Button>
          </Stack>
          <HStack>
            <Divider flex="1" />
            <Text color="fg.subtle" textStyle="sm" whiteSpace="nowrap">
              or sign up with
            </Text>
            <Divider flex="1" />
          </HStack>
          <Field.Root>
            <Field.Label>E-Mail</Field.Label>
            <Input type="email" placeholder="Your E-Mail" />
          </Field.Root>
          <Field.Root>
            <Field.Label>Password</Field.Label>
            <Input type="password" placeholder="Your Password" />
          </Field.Root>
        </Stack>
      </Card.Body>
      <Card.Footer>
        <Button width="full">Create Account</Button>
      </Card.Footer>
    </Card.Root>
  )
}

```

### With Avatar

Use the Card component to display an avatar.

```tsx
import { CheckIcon, XIcon } from 'lucide-react'
import { HStack, Stack } from 'styled-system/jsx'
import { Avatar, Button, Card, Text } from '@/components/ui'

export const App = () => {
  return (
    <Card.Root width={{ base: 'full', md: '50%' }}>
      <Card.Header>
        <HStack gap="3">
          <Avatar.Root>
            <Avatar.Image src="https://images.unsplash.com/photo-1511806754518-53bada35f930" />
            <Avatar.Fallback name="Nate Foss" />
          </Avatar.Root>
          <Stack gap="0">
            <Text fontWeight="semibold" textStyle="sm">
              Nate Foss
            </Text>
            <Text color="fg.muted" textStyle="sm">
              @natefoss
            </Text>
          </Stack>
        </HStack>
      </Card.Header>
      <Card.Body>
        <Card.Description>
          Nate Foss has requested to join your team. You can approve or decline their request.
        </Card.Description>
      </Card.Body>
      <Card.Footer>
        <Button variant="subtle" colorPalette="red" flex="1">
          <XIcon />
          Decline
        </Button>
        <Button variant="subtle" colorPalette="green" flex="1">
          <CheckIcon />
          Approve
        </Button>
      </Card.Footer>
    </Card.Root>
  )
}

```

## Props

| Prop | Default | Type |
| --- | --- | --- |
| `variant` | 'outline' | `'elevated' | 'outline' | 'subtle'` |