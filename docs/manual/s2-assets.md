# ClamShack - Assets

[ [home](index.md)
| [introduction](s1-introduction.md)
| [**assets**](s2-assets.md)
| [workflows](s3-workflows.md)
| [evaluation](s4-evaluation.md)
| [other](s5-other.md)
]

--

Every ClamShack is associated with an assets list, this association can be made only once when you create a new shack. Once you have specified a set of assets you cannot change them anymore, you would have to create a new Shack if you want to do that.

> This may be changed at some point and we may allow extra assets to be added later. For now we like how this makes sure you always now that each job that was run for this Shack has always applied to the same assets. It constrains what you can do and hence cuts down on a lot of potentially confusing extra functionality.

The assets list looks like this:

```
/Users/Shared/aapb/assets/
video/cpb-aacip-ektu19x2tppz.mp4
text/cpb-aacip-ektu19x2tppz.txt
video/cpb-aacip-c0s1okl2t02r.mp4
text/cpb-aacip-c0s1okl2t02r.txt
```

There is a top-level directory followed by relative paths from the top-level directory. The full path should point to an existing file. Note how the path gives away what asset type we are dealing with, for now we only deal with video and text assets, where the text is typically a transcript for a video.

For now we make sure that the asset names match the GUID requirements of the AAPB data, that is, they start with `cpb-aacip-` and followed by a set of digits and lowercase letters. There can be multiple assets for each GUID.

When adding assets we automatically create a source MMIF file for each asset or pair of assets for a certain GUID. The assets themselves are not stored in the Shack, instead a list of absolute asset paths to the original location is maintained.

> Creating MMIF sources does not use the code in the `mmif source` utility. That code seems oddly complex and should be revised.

MMIF source files live in the ClamShack directory in `sources` and look like this:

```python
{
  "metadata": {
    "mmif": "http://mmif.clams.ai/1.1.0"
  },
  "documents": [
    {
      "@type": "http://mmif.clams.ai/vocabulary/VideoDocument/v1",
      "properties": {
        "mime": "video/mp4",
        "id": "d1",
        "location": "file:///data/video/cpb-aacip-ektu19x2tppz.mp4"
      }
    },
    {
      "@type": "http://mmif.clams.ai/vocabulary/TextDocument/v1",
      "properties": {
        "id": "d2",
        "location": "file:///data/text/cpb-aacip-ektu19x2tppz.txt"
      }
    }
  ],
  "views": []
}
```

Note how the location has appended the relative path of the asset from the list to a the top-level directory named `file:///data`, which points to the container's data directory.

--

[ [top](index.md) | [previous](s1-introduction.md) | [next](s3-workflows.md) ]