---
type: guide
from: "MicrosoftDocs/minecraft-creator"
source: "https://github.com/MicrosoftDocs/minecraft-creator/blob/HEAD/creator/Reference/Content/EntityReference/Examples/EntityComponents/minecraftComponent_trade_table.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Entity Documentation - minecraft:trade_table

Defines this entity's ability to trade with players.


## Entity Trade Table Properties

|Name       |Default Value |Type |Description |
|:----------|:-------------|:----|:-----------|
| convert_trades_economy | false | Boolean true/false | Determines when the mob transforms, if the trades should be converted when the new mob has a economy_trade_table. | 
| display_name |  | String | Name to be displayed while trading with this entity. | 
| new_screen | false | Boolean true/false | Used to determine if trading with entity opens the new trade screen. | 
| persist_trades | false | Boolean true/false | Determines if the trades should persist when the mob transforms. | 
| table |  | String | File path relative to the behavior pack root for this entity's trades. | 

### convert_trades_economy

Determines when the mob transforms, if the trades should be converted when the new mob has a economy_trade_table. When the trades are converted, the mob will generate a new trade list with their new trade table, but then it will try to convert any of the same trades over to have the same enchantments and user data. For example, if the original has a Emerald to Enchanted Iron Sword (Sharpness 1), and the new trade also has an Emerald for Enchanted Iron Sword, then the enchantment will be Sharpness 1.

### persist_trades

Determines if the trades should persist when the mob transforms. This makes it so that the next time the mob is transformed to something with a trade_table or economy_trade_table, then it keeps their trades.


## Samples
