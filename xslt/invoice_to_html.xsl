<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
  xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
  xmlns:f="http://university.example/finance">
  <xsl:output method="html" encoding="UTF-8" indent="yes"/>
  <xsl:template match="/f:invoiceRequest">
    <html><head><meta charset="UTF-8"/><title>Phiếu thu</title></head><body>
      <h1>Phiếu thu <xsl:value-of select="@requestId"/></h1>
      <p>Người nộp: <xsl:value-of select="f:payer/f:payerName"/></p>
      <p>Mã sinh viên: <xsl:value-of select="f:payer/f:payerId"/></p>
      <p>Email: <xsl:value-of select="f:payer/f:contactEmail"/></p>
      <table border="1">
        <tr><th>STT</th><th>Mã SV</th><th>Mã môn</th><th>Tên môn</th><th>TC</th><th>Đơn giá</th><th>Thành tiền</th></tr>
        <xsl:for-each select="f:lineItems/f:line">
          <tr>
            <td><xsl:value-of select="@lineNo"/></td>
            <td><xsl:value-of select="../../f:payer/f:payerId"/></td>
            <td><xsl:value-of select="@itemCode"/></td>
            <td><xsl:value-of select="f:description"/></td><td><xsl:value-of select="@credits"/></td>
            <td><xsl:value-of select="@unitPrice"/></td><td><xsl:value-of select="@amount"/></td>
          </tr>
        </xsl:for-each>
      </table>
      <p>Tổng tín chỉ: <xsl:value-of select="f:summary/f:totalCredits"/></p>
      <p>Tổng tiền: <xsl:value-of select="f:summary/f:totalAmount"/> VND</p>
    </body></html>
  </xsl:template>
</xsl:stylesheet>
