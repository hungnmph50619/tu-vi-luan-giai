$f = "C:\Users\HUNG\Downloads\tu vi\TU_VI_SACH_PHAN_I.docx"
$pdf = "C:\Users\HUNG\Downloads\tu vi\kiem_tra\TU_VI_SACH_PHAN_I_kiemtra.pdf"
$w = New-Object -ComObject Word.Application
$w.Visible = $false; $w.DisplayAlerts = 0
$d = $w.Documents.Open($f)
$d.TablesOfContents(1).Update(); $d.Repaginate(); $d.TablesOfContents(1).Update()
$d.Fields.Update() | Out-Null
"pages=" + $d.ComputeStatistics(2)
$d.Save()
$d.ExportAsFixedFormat($pdf, 17)
$d.Close(0); $w.Quit()
