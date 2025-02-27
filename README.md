# XENONnT plot style:

This repository is a small extension to the matplotlib library in order to have some consistent plotting style for XENONnT. Please note that this reprository only contains the style files which you must use for official XENON plots, but can also be used for your private thesis. If you want to get a plot blessed you must in addition upload the code into our [PaperPlots](https://github.com/XENONnT/Paper_Plots) repository. Please refer to the repository for more information.

You can install the extension using the following instructions:

1. Download the githup repository using:
```
git clone git@github.com:XENONnT/xenon_plot_style.git
```

2. Install the package via:
```
cd xenon_plot_style
pip install .
```

or adding the option `pip install -e ...` if you want to make modifications. 

3. Import the XENONnT plotting style via: 
```
from xenonnt_plot_style import XENONPlotStyle as xps
xps.use('xenonnt')
# all other imports
```
WARNING: Please make sure that you import the `XENONPlotStyle` package first. If another package initalizes matplotlib first the extension wont work.

After importing the extension you have access to the XENONnT plotting style and the XENON logo as watermark sign for blessed plots. The extension offers a variaty of different XENON logo types. You can add the water mark to a corresponding axes in the following way:
```
fig, axes = plt.subplots()
axes.set_xenon_logo('upper right')
```
By default the XENONnT preliminary logo is used. You can change the logo type, size and transparency via the provided keyword arguments of `set_xenon_logo`. The size of the logo is automatically resized based on the figure size and the specified scaling_factor. Pleae do not hesistate to consult the python-help by pressing "shift" + "tab" or by calling `help(axes.set_xenon_logo)` in your notebook for more information. 

You can find an example notebook in `xenonnt_plot_style/examples/XENON_Plotting.ipynb`
