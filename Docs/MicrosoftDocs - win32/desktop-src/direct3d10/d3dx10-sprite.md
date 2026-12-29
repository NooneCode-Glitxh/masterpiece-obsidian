---
type: guide
from: "MicrosoftDocs/win32"
source: "https://github.com/MicrosoftDocs/win32/blob/HEAD/desktop-src/direct3d10/d3dx10-sprite.md"
licence: "CC BY 4.0"
trust: project docs
made: build.py
---

# D3DX10\_SPRITE structure

Defines position, texture, and color information about a sprite.

## Syntax


```C++
typedef struct D3DX10_SPRITE {
  D3DXMATRIX               matWorld;
  D3DXVECTOR2              TexCoord;
  D3DXVECTOR2              TexSize;
  D3DXCOLOR                ColorModulate;
  ID3D10ShaderResourceView *pTexture;
  UINT                     TextureIndex;
} D3DX10_SPRITE;
```



## Members

<dl> <dt>

**matWorld**
</dt> <dd>

Type: **[**D3DXMATRIX**](../direct3d9/d3dxmatrix.md)**

</dd> <dd>

The sprite's model-world transformation. This defines the position and orientation of the sprite in world space.

</dd> <dt>

**TexCoord**
</dt> <dd>

Type: **[**D3DXVECTOR2**](../direct3d9/d3dxvector2.md)**

</dd> <dd>

Offset from the upper-left corner of the texture indicating where the sprite image should start in the texture. **TexCoord** is in texture coordinates.

</dd> <dt>

**TexSize**
</dt> <dd>

Type: **[**D3DXVECTOR2**](../direct3d9/d3dxvector2.md)**

</dd> <dd>

A vector containing the width and height of the sprite in texture coordinates.

</dd> <dt>

**ColorModulate**
</dt> <dd>

Type: **[**D3DXCOLOR**](../direct3d9/d3dxcolor.md)**

</dd> <dd>

A color that will be multiplied with the pixel color before rendering.

</dd> <dt>

**pTexture**
</dt> <dd>

Type: **[**ID3D10ShaderResourceView**](/windows/desktop/api/d3d10/nn-d3d10-id3d10shaderresourceview)\***

</dd> <dd>

Pointer to a shader-resource view representing the sprite's texture. See [**ID3D10ShaderResourceView Interface**](/windows/desktop/api/d3d10/nn-d3d10-id3d10shaderresourceview).

</dd> <dt>

**TextureIndex**
</dt> <dd>

Type: **[**UINT**](../winprog/windows-data-types.md)**

</dd> <dd>

The index of the texture. If pTexture does not represent a texture array, then this should be 0.

</dd> </dl>

## Requirements



| Requirement | Value |
|-------------------|-------------------------------------------------------------------------------------|
| Header<br/> | <dl> <dt>D3DX10.h</dt> </dl> |



## See also

<dl> <dt>

[D3DX Structures](d3d10-graphics-reference-d3dx10-structures.md)
</dt> </dl>

 

 
