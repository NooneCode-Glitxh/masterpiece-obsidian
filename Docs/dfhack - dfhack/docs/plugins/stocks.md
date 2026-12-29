---
type: guide
from: "dfhack/dfhack"
source: "https://github.com/dfhack/dfhack/blob/HEAD/docs/plugins/stocks.rst"
licence: "Zlib, see licence file"
trust: project docs
made: build.py
---
# stocks
.. dfhack-tool::
    :summary: Enhanced fortress stock management interface.
    :tags: unavailable

When the plugin is enabled, two new hotkeys become available:

* `e` on the vanilla DF stocks screen (`z` and then select Stocks)
  will launch the fortress-wide stock management screen.
* `i` when a stockpile is selected in `q` mode will launch the
  stockpile inventory management screen.

## Usage
::

    enable stocks
    stocks show

Running ``stocks show`` will bring you to the fortress-wide stock management
screen from wherever you are.
