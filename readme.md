### BLENDER 5.x NOTICE: 
The plugin has been updated to work with Blender 5.0+. The `bgl` module has been removed and replaced with the modern `gpu.state` API. This version requires Blender 5.0 or later. For Blender 4.x support, use an earlier release.


### BLENDER 4.x NOTICE: 
The plugin has been updated to work with 4.x, personally tested on Blender 4.1 on Ubuntu Linux. If you see anything misbehaving, please submit an issue.


<p align="center">
    <img src="sprytile-logo.png?raw=true" height="100px"/>
    <h1 align="center">ReSprytile</h1>
    <h2 align="center">Fork of Sprytile Painter</h2>
    <h3 align="center">Updated for Blender 5.0</h3>
    <h4 align="center">
        A <img src="https://download.blender.org/institute/logos/blender-socket.png" height="20px"/> addon for creating tile based low spec 3D scenes. (Unofficial port for blender 5.0)
    </h4>
  <br>
</p>

### Features

* Tile building: Build your mesh directly with tiles, skip tedious UV mapping while quickly rotating and flipping tiles.
* UV painting: Create your mesh with other Blender tools, then quickly UV map them to your tiles. Spend less time in the UV editor.
* Pixel grid tools: Keep your mesh aligned to the grid with pixel translation, move vertices around with confidence.

### Demo:

![Timelapse](https://img.itch.io/aW1hZ2UvOTg5NjYvNTE3NTczLmdpZg==/250x600/mDFwN0.gif)

### Download:

Download from [releases](https://github.com/ionthedev/ReSprytile/releases).

### Getting Started:

* [Sprytile Basics Tutorial](http://docs.sprytile.xyz/quick-start/) ([video](https://youtu.be/-ezYZgMp-R0)) 
* Blender 2.8 specific [tips](https://itch.io/post/1034106)

### Community:

* Chat with the fellow users in the [Discord server](http://discord.sprytile.xyz/)
* Showcase your work or ask for support in the [forum](https://chemikhazi.itch.io/sprytile/community)

### Issue/Feature requests:
Bug reports for this port can be submitted to [GitHub issues](https://github.com/ionthedev/ReSprytile/issues)

### Known Issues
* Zooming too much can result in your palette dispearing. SAVE and RE-OPEN your blend file to get your palette back. Palette Position Reset button coming soon.

### Acknowledgments:

The bulk of Blender 2.8 porting work by was done by [Yonnji](https://github.com/Yonnji) and [ologon](https://github.com/ologon), with additional contributions by [brandy92](https://github.com/brandy92). 
The bulk of the Blender 3.x porting work was done by [IonTheDev](https://github.com/IonTheDev). 
The bulk of the Blender 4.x porting was done by [Taron686](https://github.com/Taron686).
The Blender 5.0 port (removing `bgl` module dependency) was contributed by the community.


I simply just picked up the torch for this project, Python is not my native language and I am learning it as I develope this fork. 
