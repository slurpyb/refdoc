# Date Picker (WIP)

An input component for selecting dates with a calendar interface.

```tsx
'use client'
import { Portal } from '@ark-ui/react/portal'
import { DatePicker } from '@/components/ui'

export const App = () => {
  return (
    <DatePicker.Root>
      <DatePicker.Label>Select Date</DatePicker.Label>
      <DatePicker.Control>
        <DatePicker.Input placeholder="Select a date" />
        <DatePicker.Trigger>📅</DatePicker.Trigger>
        <DatePicker.ClearTrigger>Clear</DatePicker.ClearTrigger>
      </DatePicker.Control>
      <Portal>
        <DatePicker.Positioner>
          <DatePicker.Content>
            <DatePicker.View view="day">
              <DatePicker.Context>
                {(datePicker) => (
                  <>
                    <DatePicker.ViewControl>
                      <DatePicker.PrevTrigger>‹</DatePicker.PrevTrigger>
                      <DatePicker.ViewTrigger>
                        <DatePicker.RangeText />
                      </DatePicker.ViewTrigger>
                      <DatePicker.NextTrigger>›</DatePicker.NextTrigger>
                    </DatePicker.ViewControl>
                    <DatePicker.Table>
                      <DatePicker.TableHead>
                        <DatePicker.TableRow>
                          {datePicker.weekDays.map((weekDay, id) => (
                            <DatePicker.TableHeader key={id}>
                              {weekDay.short}
                            </DatePicker.TableHeader>
                          ))}
                        </DatePicker.TableRow>
                      </DatePicker.TableHead>
                      <DatePicker.TableBody>
                        {datePicker.weeks.map((week, id) => (
                          <DatePicker.TableRow key={id}>
                            {week.map((day, id) => (
                              <DatePicker.TableCell key={id} value={day}>
                                <DatePicker.TableCellTrigger>{day.day}</DatePicker.TableCellTrigger>
                              </DatePicker.TableCell>
                            ))}
                          </DatePicker.TableRow>
                        ))}
                      </DatePicker.TableBody>
                    </DatePicker.Table>
                  </>
                )}
              </DatePicker.Context>
            </DatePicker.View>
            <DatePicker.View view="month">
              <DatePicker.Context>
                {(datePicker) => (
                  <>
                    <DatePicker.ViewControl>
                      <DatePicker.PrevTrigger>‹</DatePicker.PrevTrigger>
                      <DatePicker.ViewTrigger>
                        <DatePicker.RangeText />
                      </DatePicker.ViewTrigger>
                      <DatePicker.NextTrigger>›</DatePicker.NextTrigger>
                    </DatePicker.ViewControl>
                    <DatePicker.Table>
                      <DatePicker.TableBody>
                        {datePicker
                          .getMonthsGrid({ columns: 4, format: 'short' })
                          .map((months, id: number) => (
                            <DatePicker.TableRow key={id}>
                              {months.map((month, id: number) => (
                                <DatePicker.TableCell key={id} value={month.value}>
                                  <DatePicker.TableCellTrigger>
                                    {month.label}
                                  </DatePicker.TableCellTrigger>
                                </DatePicker.TableCell>
                              ))}
                            </DatePicker.TableRow>
                          ))}
                      </DatePicker.TableBody>
                    </DatePicker.Table>
                  </>
                )}
              </DatePicker.Context>
            </DatePicker.View>
            <DatePicker.View view="year">
              <DatePicker.Context>
                {(datePicker) => (
                  <>
                    <DatePicker.ViewControl>
                      <DatePicker.PrevTrigger>‹</DatePicker.PrevTrigger>
                      <DatePicker.ViewTrigger>
                        <DatePicker.RangeText />
                      </DatePicker.ViewTrigger>
                      <DatePicker.NextTrigger>›</DatePicker.NextTrigger>
                    </DatePicker.ViewControl>
                    <DatePicker.Table>
                      <DatePicker.TableBody>
                        {datePicker.getYearsGrid({ columns: 4 }).map((years, id: number) => (
                          <DatePicker.TableRow key={id}>
                            {years.map((year, id: number) => (
                              <DatePicker.TableCell key={id} value={year.value}>
                                <DatePicker.TableCellTrigger>
                                  {year.label}
                                </DatePicker.TableCellTrigger>
                              </DatePicker.TableCell>
                            ))}
                          </DatePicker.TableRow>
                        ))}
                      </DatePicker.TableBody>
                    </DatePicker.Table>
                  </>
                )}
              </DatePicker.Context>
            </DatePicker.View>
          </DatePicker.Content>
        </DatePicker.Positioner>
      </Portal>
    </DatePicker.Root>
  )
}

```

## Installation

Use the Park UI CLI to add the Date-picker component to your project:

```bash
npx @park-ui/cli add date-picker
```

## Usage

```tsx
import { DatePicker } from '@/components/ui'
```

```tsx
<DatePicker.Root>
  <DatePicker.Control>
    <DatePicker.Input />
    <DatePicker.Trigger>
      <DatePicker.ClearTrigger />
    </DatePicker.Trigger>
  </DatePicker.Control>
  <DatePicker.Positioner>
    <DatePicker.Content>
      <DatePicker.View view="day">
        <DatePicker.ViewControl>
          <DatePicker.PrevTrigger />
          <DatePicker.ViewTrigger />
          <DatePicker.NextTrigger />
        </DatePicker.ViewControl>
        <DatePicker.Table />
      </DatePicker.View>
    </DatePicker.Content>
  </DatePicker.Positioner>
</DatePicker.Root>
```

## Props

### Root

| Prop | Default | Type |
| --- | --- | --- |
| `closeOnSelect` | true | `boolean`<br/>Whether the calendar should close after the date selection is complete.
This is ignored when the selection mode is `multiple`. |
| `defaultView` | \day\ | `DateView`<br/>The default view of the calendar |
| `lazyMount` | false | `boolean`<br/>Whether to enable lazy mounting |
| `locale` | \en-US\ | `string`<br/>The locale (BCP 47 language tag) to use when formatting the date. |
| `maxView` | \year\ | `DateView`<br/>The maximum view of the calendar |
| `minView` | \day\ | `DateView`<br/>The minimum view of the calendar |
| `outsideDaySelectable` | false | `boolean`<br/>Whether day outside the visible range can be selected. |
| `selectionMode` | \single\ | `SelectionMode`<br/>The selection mode of the calendar.
- `single` - only one date can be selected
- `multiple` - multiple dates can be selected
- `range` - a range of dates can be selected |
| `skipAnimationOnMount` | false | `boolean`<br/>Whether to allow the initial presence animation. |
| `timeZone` | \UTC\ | `string`<br/>The time zone to use |
| `unmountOnExit` | false | `boolean`<br/>Whether to unmount on exit. |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `defaultFocusedValue` | - | `DateValue`<br/>The initial focused date when rendered.
Use when you don't need to control the focused date of the date picker. |
| `defaultOpen` | - | `boolean`<br/>The initial open state of the date picker when rendered.
Use when you don't need to control the open state of the date picker. |
| `defaultValue` | - | `DateValue[]`<br/>The initial selected date(s) when rendered.
Use when you don't need to control the selected date(s) of the date picker. |
| `disabled` | - | `boolean`<br/>Whether the calendar is disabled. |
| `fixedWeeks` | - | `boolean`<br/>Whether the calendar should have a fixed number of weeks.
This renders the calendar with 6 weeks instead of 5 or 6. |
| `focusedValue` | - | `DateValue`<br/>The controlled focused date. |
| `format` | - | `(date: DateValue, details: LocaleDetails) => string`<br/>The format of the date to display in the input. |
| `id` | - | `string`<br/>The unique identifier of the machine. |
| `ids` | - | `Partial<{ root: string; label: (index: number) => string; table: (id: string) => string; tableHeader: (id: string) => string; tableBody: (id: string) => string; tableRow: (id: string) => string; content: string; ... 10 more ...; positioner: string; }>`<br/>The ids of the elements in the date picker. Useful for composition. |
| `immediate` | - | `boolean`<br/>Whether to synchronize the present change immediately or defer it to the next frame |
| `inline` | - | `boolean`<br/>Whether to render the date picker inline |
| `isDateUnavailable` | - | `(date: DateValue, locale: string) => boolean`<br/>Returns whether a date of the calendar is available. |
| `max` | - | `DateValue`<br/>The maximum date that can be selected. |
| `min` | - | `DateValue`<br/>The minimum date that can be selected. |
| `name` | - | `string`<br/>The `name` attribute of the input element. |
| `numOfMonths` | - | `number`<br/>The number of months to display. |
| `onExitComplete` | - | `VoidFunction`<br/>Function called when the animation ends in the closed state |
| `onFocusChange` | - | `(details: FocusChangeDetails) => void`<br/>Function called when the focused date changes. |
| `onOpenChange` | - | `(details: OpenChangeDetails) => void`<br/>Function called when the calendar opens or closes. |
| `onValueChange` | - | `(details: ValueChangeDetails) => void`<br/>Function called when the value changes. |
| `onViewChange` | - | `(details: ViewChangeDetails) => void`<br/>Function called when the view changes. |
| `open` | - | `boolean`<br/>The controlled open state of the date picker |
| `parse` | - | `(value: string, details: LocaleDetails) => DateValue | undefined`<br/>Function to parse the date from the input back to a DateValue. |
| `placeholder` | - | `string`<br/>The placeholder text to display in the input. |
| `positioning` | - | `PositioningOptions`<br/>The user provided options used to position the date picker content |
| `present` | - | `boolean`<br/>Whether the node is present (controlled by the user) |
| `readOnly` | - | `boolean`<br/>Whether the calendar is read-only. |
| `startOfWeek` | - | `number`<br/>The first day of the week.
 `0` - Sunday
 `1` - Monday
 `2` - Tuesday
 `3` - Wednesday
 `4` - Thursday
 `5` - Friday
 `6` - Saturday |
| `translations` | - | `IntlTranslations`<br/>The localized messages to use. |
| `value` | - | `DateValue[]`<br/>The controlled selected date(s). |
| `view` | - | `DateView`<br/>The view of the calendar |

### Input

| Prop | Default | Type |
| --- | --- | --- |
| `fixOnBlur` | true | `boolean`<br/>Whether to fix the input value on blur. |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `index` | - | `number`<br/>The index of the input to focus. |

### PresetTrigger

| Prop | Default | Type |
| --- | --- | --- |
| `value`* | - | `PresetTriggerValue` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |

### Table

| Prop | Default | Type |
| --- | --- | --- |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `columns` | - | `number` |

### TableCell

| Prop | Default | Type |
| --- | --- | --- |
| `value`* | - | `number | DateValue` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |
| `columns` | - | `number` |
| `disabled` | - | `boolean` |
| `visibleRange` | - | `VisibleRange` |

### View

| Prop | Default | Type |
| --- | --- | --- |
| `view`* | - | `DateView` |
| `asChild` | - | `boolean`<br/>Use the provided child element as the default rendered element, combining their props and behavior. |