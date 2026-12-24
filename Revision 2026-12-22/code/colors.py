"""Color maps of all nuclide charts (scripts 2, 7, 10 and Fig. 3). Change a color here and redraw.
DIV: signed values, blue negative, pale yellow near zero, red positive. DEP: local dips purple, peaks green. PAL: one map per quantity.
No map contains white: white is kept for places without a value."""
from matplotlib.colors import LinearSegmentedColormap
DIV=LinearSegmentedColormap.from_list('div',list(zip((0,.17,.35,.475,.5,.525,.65,.83,1),['#123b78','#1976b5','#70b8db','#b4d9ea','#f7eba8','#fbcf9d','#f29a5c','#d8492a','#8c1535'])))   # zero is pale yellow, never white, so that no cell looks empty
PAL={'D3':['#fde9a8','#fdc45f','#f58b3a','#d13b55','#7b2382','#2c1258'],'gap':['#f3ec9c','#c6db6c','#6dbb6c','#1f8f83','#1d5a7a','#2b2355'],'Vpn':['#fbd9c2','#f9b294','#f0707f','#b9328d','#5c1b7c','#280f45']}
PAL={k:LinearSegmentedColormap.from_list(k,v) for k,v in PAL.items()}
DEP=LinearSegmentedColormap.from_list('dep',list(zip((0,.17,.35,.475,.5,.525,.65,.83,1),['#4a1470','#8a4aa3','#bd8ccd','#dcc0e6','#f7eba8','#c2e4b9','#8cc98a','#3f9c50','#0d4f25'])))
