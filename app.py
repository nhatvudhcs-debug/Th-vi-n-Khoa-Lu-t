import webview

url = "https://script.google.com/macros/s/AKfycbxzdzf3Y2LnsSXsMD1QZbFQ2-Fpw1VL1sPLuUuF2Iwp-erdKgDCov9LIOekkQTWBT7J/exec"

if __name__ == '__main__':
    webview.create_window('Thư viện Khoa Luật', url, width=1200, height=750)
    webview.start()
