---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/ScriptAPI/minecraft/debug-utilities/DiagnosticsChartViewOptions.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---
# DiagnosticsChartViewOptions Interface

Configuration options for registering a chart-based diagnostics view.

## Properties

### **chartType**
`chartType: DiagnosticsChartDisplayType;`

The display type for the chart (e.g. line chart, stacked line chart, stacked bar chart).

Type: [*DiagnosticsChartDisplayType*](DiagnosticsChartDisplayType.md)

### **targetValue**
`targetValue?: number;`

Optional target value to display as a reference line on the chart.

Type: *number*

### **tickRange**
`tickRange?: number;`

Optional number of ticks to display along the chart's time axis.

Type: *number*

### **yAxisLabel**
`yAxisLabel?: string;`

Optional label for the chart's Y axis.

Type: *string*
