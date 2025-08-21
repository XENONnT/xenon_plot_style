from datetime import date, datetime
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

class ScienceRunExposure():
    """Class to plot the exposure of a science run and to shade
    regions of data taking according to different calibration
    sources.
    """

    colorcode={
        'none': 'skyblue',
        'kr-83m': 'mediumseagreen',
        'ybe': 'gold',
        'rn-220': 'pink',
        'th-232': 'lime',
        'y88': 'orange',
        'rn-222': 'crimson',
        'ambe': 'darkblue',
        'ar-37': 'purple',
        'led': 'gray',
        'neutron': 'darkgreen',
        'bkg_w_high_kr': '#008080',
    }

    labels={
        'none': 'Science Data',
        'kr-83m': '$^{83\\rm{m}}\\rm{Kr}$',
        'ybe': '$^{88}\\rm{YBe}$',
        'rn-220': '$^{220}\\rm{Rn}$',
        'th-232': '$^{232}\\rm{Th}$',
        'y88': '$^{88}\\rm{Y}$',
        'rn-222': '$^{222}\\rm{Rn}$',
        'ambe': 'AmBe',
        'ar-37': '$^{37}\\rm{Ar}$',
        'led': 'LED',
        'neutron': 'NG',
        'bkg_w_high_kr': 'high-$^{85}\\rm{Kr}$\nscience data',
    }

    def __init__(self, axis=None, **kwargs):
        """
        :param axis: Matplotlib axis shaded regions or exposure
            plot should be added to.
        :param kwargs: Key word arguments passed to plt.subplots
            if no axis is given.
        """
        if axis:
            self.axis = axis
            self.figure = axis.get_figure()
        else:
            self._init_exposure_plot(**kwargs)

    def _init_exposure_plot(self, **kwargs):
        """Function which defines figure and axis in which 
        plots should be added to. They are defined as 
        self.fig and self.axis.
        """
        fig, axis = plt.subplots(**kwargs)
        self.fig = fig
        self.axis = axis

    def add_sources_to_plot(self,
                            dataframe: pd.DataFrame,
                            sr_tag: str = '',
                            add_label=True,
                            indicate_s1_only=True
                           ):
        """Adds color coded sources to the initalized figure.

        :param dataframe: Pandas Dataframe containing run information from
            st.select_runs
        :param sr_tag: Science run tag to indicate data with this tag. If 
            specified indicates regions by changing the alpha value in 
            which data has been tagged. 
        :param add_labe: Adds source label to plot if true.
        :param indicate_s1_only: Indicates regions in which S1-only data
            was taken in black shaded.
        """
        # Plot all sources:
        for source in self.labels.keys():
            self._plot_single_source(dataframe, source, add_label=add_label)

        # Plot again all source, but only with science run tag
        # to make color alpha higher.
        if sr_tag:
            for source in self.labels.keys():
                _has_tag = dataframe['tags'].apply(lambda x: sr_tag in x)
                _dataframe = dataframe.loc[_has_tag, :]
                self._plot_single_source(_dataframe, source, add_label=False)

        # Make dark shade for s1 only runs:
        if indicate_s1_only:
            df_s1_only = dataframe.loc[dataframe['tags'].apply(lambda x: 's1_only' in x)]
            self._plot_s1_only(df_s1_only)

    def _plot_single_source(self, dataframe, source, add_label=True):
        '''Plot data for a given source.'''
        _is_run_of_source = dataframe.source==source
        dataframe = dataframe[_is_run_of_source]

        _is_first_plot = True
        for start, end in zip(dataframe.start, dataframe.end):
            if pd.isna(end):
                continue
            
            label = None
            if add_label and _is_first_plot:
                label = self.labels[source]
                
            self.axis.axvspan(
                start, end, edgecolor=None,
                facecolor=self.colorcode[source],
                alpha=0.5, label=label)
            _is_first_plot = False

    def _plot_s1_only(self, dataframe):
        """Plots dark shaded region for S1 only"""
        for start, end in zip(dataframe.start, dataframe.end):
            if pd.isna(end):
                continue
            self.axis.axvspan(
                start, end, edgecolor=None,
                facecolor='k', alpha=0.3
            )

    def add_exposure(self, df_runs: pd.DataFrame, label=None, final_date=None, **kwargs):
        """Adds exposure of given DataFrame using specified label.
        
        Parameters:
        - df_runs: DataFrame with 'end' and 'livetime' columns
        - label: optional label for the legend
        - final_date: optional datetime (or string) to extend the exposure curve flat
        """
        # Convert string to datetime if needed
        if isinstance(df_runs['end'].values[0], str):
            df_runs['end'] = pd.to_datetime(df_runs['end'])

        _df_sorted = df_runs.sort_values('end')
        livetime = pd.to_timedelta(_df_sorted['livetime'])
        livetime = [lt.to_timedelta64().astype(np.int64)/1e9 for lt in livetime]  # in seconds

        exposure_days = np.cumsum(livetime) / (3600 * 24)
        dates = _df_sorted['end'].tolist()

        # If final_date is given, extend the exposure flat to that date
        if final_date is not None:
            final_date = pd.to_datetime(final_date)
            last_date = dates[-1]
            if final_date > last_date:
                dates.append(final_date)
                exposure_days = np.append(exposure_days, exposure_days[-1])  # Flat extension

        total_time = np.sum(livetime)
        if label:
            label = f'{label}{total_time/3600/24:.1f} d'

        self.axis.plot(dates, exposure_days, label=label, **kwargs)