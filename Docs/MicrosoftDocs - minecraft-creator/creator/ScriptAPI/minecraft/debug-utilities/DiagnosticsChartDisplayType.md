---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/DiagnosticsChartDisplayType.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DiagnosticsChartDisplayType Enumeration

The display type for the chart (e.g. line chart, stacked line chart, stacked bar chart).

## Constants
### **LineChart**
`LineChart = 0`

Represents a simple line graph chart where the X axis is time and the Y axis is the user driven data.
### **StackedLineChart**
`StackedLineChart = 1`

Indicates that the view or stat has not been registered.
### **StackedBarChart**
`StackedBarChart = 2`

Represents a line graph chart where the X axis is time and the Y axis is a collection of multiple the user driven data entries that are visually stacked on top of each other.
