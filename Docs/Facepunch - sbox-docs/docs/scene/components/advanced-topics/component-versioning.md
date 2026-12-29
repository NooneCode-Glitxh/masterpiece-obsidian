---
type: guide
from: "Facepunch/sbox-docs"
source: "https://github.com/Facepunch/sbox-docs/blob/HEAD/docs/scene/components/advanced-topics/component-versioning.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# Component Versioning

You can define upgraders for components. Useful when making a breaking change to a component such as property renaming, or new data structures.

An example component upgrader is shown below:

```csharp
public sealed class MyComponent : Component
{
    // [Property] public string StringProperty { get; set; }
    // [Property] public string NewStringProperty { get; set; }
	[Property] public string[] StringPropertyArray { get; set; }

	public override int ComponentVersion => 2;
 
 	/// <summary>
	/// Defines the first upgrade for MyComponent, which deletes StringProperty and replaces it with NewStringProperty.
	/// </summary>
	/// <param name="json"></param>
	[JsonUpgrader( typeof( MyComponent ), 1 )]
	private static void StringPropertyUpgrader( JsonObject json )
	{
		if ( !json.TryGetPropertyValue( "StringProperty", out var oldNode ) )
			return;

		json.Remove( "StringProperty" );
		json["NewStringProperty"] = (string)oldNode;
	}
 
 	/// <summary>
	/// Defines the second upgrade for MyComponent, which deletes NewStringProperty and replaces it with an array of strings, StringPropertyArray.
	/// </summary>
	/// <param name="json"></param>
	[JsonUpgrader( typeof( MyComponent ), 2 )]
	private static void StringPropertyIntoArray( JsonObject json )
	{
		if ( !json.TryGetPropertyValue( "NewStringProperty", out var oldNode ) )
			return;

		// Deletes NewStringProperty
		json.Remove( "NewStringProperty" );

		// Creates a JsonArray object which we're going to put our old property inside of.
		var jsonArray = new JsonArray
		{
			(string)oldNode
		};

		json["StringPropertyArray"] = jsonArray;
	}
}
```


Your component has a property called `ComponentVersion`, which by default is set to 0.  Make sure to set it to your newest version when you add an upgrader:

```csharp
public sealed class MyComponent : Component
{
	public override int ComponentVersion => 2;
}
```


Upgrades are chained, so if you're a few versions out of date, it'll run every upgrade that has been missed.
