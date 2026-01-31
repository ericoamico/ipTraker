import wx
import globalPluginHandler
import ui
import api
import wx.lib.dialogs
from scriptHandler import script
from . import utils

class IPInfoDialog(wx.Dialog):
    def __init__(self, parent):
        super().__init__(parent, title="Consultar IP", size=(400, 200))
        self.Center()
        panel = wx.Panel(self)

        sizer = wx.BoxSizer(wx.VERTICAL)

        label = wx.StaticText(panel, label="Digite o IP:")
        self.input = wx.TextCtrl(panel)
        self.input.SetFocus()

        self.resultText = wx.StaticText(panel, label="")

        btn = wx.Button(panel, label="Consultar")
        btn.Bind(wx.EVT_BUTTON, self.onSearch)

        sizer.Add(label, 0, wx.ALL, 5)
        sizer.Add(self.input, 0, wx.EXPAND | wx.ALL, 5)
        sizer.Add(btn, 0, wx.ALL | wx.ALIGN_LEFT, 5)
        sizer.Add(self.resultText, 0, wx.ALL | wx.EXPAND, 5)

        panel.SetSizer(sizer)

    def onSearch(self, event):
        ip = self.input.GetValue().strip()
        if not ip:
            self.resultText.SetLabel("Digite um IP válido.")
            return
        data = utils.get_ip_info(ip)
        if "erro" in data:
            result = data["erro"]
        else:
            result = f"{data['city']}, {data['regionName']}, {data['country']} - {data['org']}"
        self.resultText.SetLabel(result)
        ui.message(result)
        self.input.SetFocus()


class GlobalPlugin(globalPluginHandler.GlobalPlugin):

    @script(description="Mostra informações públicas de um IP")
    def script_showIpInfo(self, gesture):
        app = wx.App(False)
        dlg = IPInfoDialog(None)
        dlg.ShowModal()
        dlg.Destroy()
        app.MainLoop()

    __gestures = {
        "kb:NVDA+i": "showIpInfo"
    }
