from unittest.mock import patch

from livelossplot import PlotLosses
from livelossplot.outputs import BokehPlot


def test_bokeh_plot(tmp_path):
    output_file = tmp_path / 'bokeh_output.html'
    plot = BokehPlot(max_cols=2, output_file=str(output_file), auto_open=False)
    liveplot = PlotLosses(outputs=[plot], mode='script')

    with patch.object(plot.plotting, 'show') as show:
        for i in range(3):
            liveplot.update({'acc': 0.6, 'loss': 1 / (i + 1), 'duration': i + 1})
            liveplot.send()

    show.assert_not_called()
    positions = {(row, column) for child, row, column in plot.grid.children if hasattr(child, 'title')}
    assert positions == {(0, 0), (0, 1), (1, 0)}
    assert '<script' in output_file.read_text()
