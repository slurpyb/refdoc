# File Upload

A component for selecting and uploading files from the user's device.

```tsx
import { UploadIcon } from 'lucide-react'
import { Button, FileUpload } from '@/components/ui'

export const App = () => {
  return (
    <FileUpload.Root>
      <FileUpload.HiddenInput />
      <FileUpload.Trigger asChild>
        <Button variant="outline" size="sm">
          <UploadIcon /> Upload file
        </Button>
      </FileUpload.Trigger>
      <FileUpload.List clearable showSize />
    </FileUpload.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the File-upload component to your project:

```bash
npx @park-ui/cli add file-upload
```

## Usage

```tsx
import { FileUpload } from '@/components/ui'
```

```tsx
<FileUpload.Root>
  <FileUpload.HiddenInput />
  <FileUpload.Label />
  <FileUpload.Dropzone>
    <FileUpload.DropzoneContent />
  </FileUpload.Dropzone>
  <FileUpload.Trigger />
  <FileUpload.ItemGroup>
    <FileUpload.Item>
      <FileUpload.ItemPreview />
      <FileUpload.ItemFileName />
      <FileUpload.ItemSizeText />
      <FileUpload.ItemDeleteTrigger />
    </FileUpload.Item>
  </FileUpload.ItemGroup>
</FileUpload.Root>
```

## Shortcuts

The `FileUpload` component also provides a set of shortcuts for common use cases.

### FileUpload.Items

By default, the `FileUpload.Items` shortcut renders the list of uploaded files.

```tsx
<FileUpload.ItemGroup>
  <FileUpload.Context>
    {({ acceptedFiles }) =>
      acceptedFiles.map((file) => (
        <FileUpload.Item key={file.name} file={file}>
          <FileUpload.ItemPreview />
          <FileUpload.ItemName />
          <FileUpload.ItemSizeText />
          <FileUpload.ItemDeleteTrigger />
        </FileUpload.Item>
      ))
    }
  </FileUpload.Context>
</FileUpload.ItemGroup>
```

This might be more concise if you don't need to customize the file upload items:

```tsx
<FileUpload.ItemGroup>
  <FileUpload.Items />
</FileUpload.ItemGroup>
```

### FileUpload.List

The `FileUpload.List` shortcut renders the list of uploaded files. It composes the `FileUpload.ItemGroup` and `FileUpload.Items` components.

```tsx
<FileUpload.List />
```

is the same as:

```tsx
<FileUpload.ItemGroup>
  <FileUpload.Items />
</FileUpload.ItemGroup>
```

## Examples

### Accepted Files

Specify the accepted file types for upload using the `accept` prop.

<ComponentExample name="acceptedFiles" />

### Multiple Files

Upload multiple files at once using the `maxFiles` prop.

<ComponentExample name="maxFiles" />

### Image Preview

Use the `FileUpload.ItemPreviewImage` component to render a preview of image files.

<ComponentExample name="imagePreview" />

### Directory

Use the `directory` prop to allow selecting a directory instead of a file.

```tsx
import { FolderUpIcon } from 'lucide-react'
import { Button, FileUpload } from '@/components/ui'

export const App = () => {
  return (
    <FileUpload.Root directory>
      <FileUpload.HiddenInput />
      <FileUpload.Trigger asChild>
        <Button variant="outline" size="sm">
          <FolderUpIcon /> Upload directory
        </Button>
      </FileUpload.Trigger>
      <FileUpload.List />
    </FileUpload.Root>
  )
}

```

### Media Capture

Use the `capture` prop to capture and upload media directly from the device camera or microphone.

:::info

The `capture` prop is only supported on mobile devices.

:::

<ComponentExample name="mediaCapture" />

### Dropzone

Drop multiple files inside the dropzone. Use the `maxFiles` prop to limit the number of files that can be uploaded at once.

```tsx
import { UploadIcon } from 'lucide-react'
import { Box } from 'styled-system/jsx'
import { FileUpload, Icon } from '@/components/ui'

export const App = () => {
  return (
    <FileUpload.Root>
      <FileUpload.HiddenInput />
      <FileUpload.Dropzone>
        <Icon color="fg.muted" size="lg" mb="4">
          <UploadIcon />
        </Icon>
        <Box>Drag and drop files here</Box>
        <Box color="fg.muted">.png, .jpg up to 5MB</Box>
      </FileUpload.Dropzone>
      <FileUpload.List />
    </FileUpload.Root>
  )
}

```

### Input

Use the `FileInput` component to create a trigger that looks like a text input.

<ComponentExample name="withInput" />

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `size` | 'md' | `'md'` |
| `allowDrop` | true | `boolean`<br/>Whether to allow drag and drop in the dropzone element |
| `locale` | \en-US\ | `string`<br/>The current locale. Based on the BCP 47 definition. |
| `maxFiles` | 1 | `number`<br/>The maximum number of files |
| `maxFileSize` | Infinity | `number`<br/>The maximum file size in bytes |
| `minFileSize` | 0 | `number`<br/>The minimum file size in bytes |
| `preventDocumentDrop` | true | `boolean`<br/>Whether to prevent the drop event on the document |
| `accept` | - | `Record<string, string[]> | FileMimeType | FileMimeType[]`<br/>The accept file types |
| `acceptedFiles` | - | `File[]`<br/>The controlled accepted files |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `capture` | - | `'user' | 'environment'`<br/>The default camera to use when capturing media |
| `defaultAcceptedFiles` | - | `File[]`<br/>The default accepted files when rendered.
Use when you don't need to control the accepted files of the input. |
| `directory` | - | `boolean`<br/>Whether to accept directories, only works in webkit browsers |
| `disabled` | - | `boolean`<br/>Whether the file input is disabled |
| `ids` | - | `Partial<{
  root: string
  dropzone: string
  hiddenInput: string
  trigger: string
  label: string
  item: (id: string) => string
  itemName: (id: string) => string
  itemSizeText: (id: string) => string
  itemPreview: (id: string) => string
}>`<br/>The ids of the elements. Useful for composition. |
| `invalid` | - | `boolean`<br/>Whether the file input is invalid |
| `name` | - | `string`<br/>The name of the underlying file input |
| `onFileAccept` | - | `(details: FileAcceptDetails) => void`<br/>Function called when the file is accepted |
| `onFileChange` | - | `(details: FileChangeDetails) => void`<br/>Function called when the value changes, whether accepted or rejected |
| `onFileReject` | - | `(details: FileRejectDetails) => void`<br/>Function called when the file is rejected |
| `required` | - | `boolean`<br/>Whether the file input is required |
| `transformFiles` | - | `(files: File[]) => Promise<File[]>`<br/>Function to transform the accepted files to apply transformations |
| `translations` | - | `IntlTranslations`<br/>The localized messages to use. |
| `validate` | - | `(file: File, details: FileValidateDetails) => FileError[] | null`<br/>Function to validate a file |

### Dropzone

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `disableClick` | - | `boolean`<br/>Whether to disable the click event on the dropzone |

### Item

| Prop | Default | Type |
| --- | --- | --- |
| `file`* | - | `File` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |

### ItemPreview

| Prop | Default | Type |
| --- | --- | --- |
| `type` | '.*' | `string`<br/>The file type to match against. Matches all file types by default. |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |