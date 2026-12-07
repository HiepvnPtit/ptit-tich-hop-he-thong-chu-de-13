<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
  xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
  xmlns:a="http://university.example/academic"
  xmlns="http://university.example/finance"
  exclude-result-prefixes="a">
  <xsl:output method="xml" encoding="UTF-8" indent="yes"/>
  <xsl:param name="theoryRate"/>
  <xsl:param name="labRate"/>
  <xsl:template match="/a:registration">
    <invoiceRequest schemaVersion="1.0" requestId="INV-{@registrationId}" currency="VND">
      <payer>
        <payerId><xsl:value-of select="a:student/a:studentId"/></payerId>
        <payerName><xsl:value-of select="a:student/a:fullName"/></payerName>
        <contactEmail><xsl:value-of select="a:student/a:email"/></contactEmail>
      </payer>
      <billingPeriod><xsl:value-of select="@semester"/></billingPeriod>
      <issueDate><xsl:value-of select="substring-before(@submittedAt, 'T')"/></issueDate>
      <lineItems>
        <xsl:for-each select="a:courses/a:course">
          <xsl:variable name="unit">
            <xsl:choose>
              <xsl:when test="@kind='LAB'"><xsl:value-of select="$labRate"/></xsl:when>
              <xsl:otherwise><xsl:value-of select="$theoryRate"/></xsl:otherwise>
            </xsl:choose>
          </xsl:variable>
          <line lineNo="{position()}" itemCode="{a:courseCode}" kind="{@kind}"
                credits="{a:credits}" unitPrice="{$unit}"
                amount="{a:credits * $unit}">
            <description><xsl:value-of select="a:courseName"/></description>
          </line>
        </xsl:for-each>
      </lineItems>
      <xsl:variable name="theoryCredits" select="sum(a:courses/a:course[@kind='THEORY']/a:credits)"/>
      <xsl:variable name="labCredits" select="sum(a:courses/a:course[@kind='LAB']/a:credits)"/>
      <xsl:variable name="theoryAmount" select="$theoryCredits * $theoryRate"/>
      <xsl:variable name="labAmount" select="$labCredits * $labRate"/>
      <xsl:variable name="totalCredits" select="sum(a:courses/a:course/a:credits)"/>
      <summary>
        <xsl:if test="$theoryCredits &gt; 0">
          <subtotal kind="THEORY" credits="{$theoryCredits}" amount="{$theoryAmount}"/>
        </xsl:if>
        <xsl:if test="$labCredits &gt; 0">
          <subtotal kind="LAB" credits="{$labCredits}" amount="{$labAmount}"/>
        </xsl:if>
        <totalCredits><xsl:value-of select="$totalCredits"/></totalCredits>
        <totalAmount><xsl:value-of select="$theoryAmount + $labAmount"/></totalAmount>
      </summary>
    </invoiceRequest>
  </xsl:template>
</xsl:stylesheet>
