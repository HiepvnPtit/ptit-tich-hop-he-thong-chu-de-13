<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
  xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
  xmlns:a3="http://university.example/academic/v3"
  xmlns="http://university.example/academic">
  <xsl:output method="xml" encoding="UTF-8" indent="yes"/>
  <xsl:template match="/a3:registration">
    <registration schemaVersion="2.1" registrationId="{@registrationId}" semester="{@semester}" submittedAt="{@submittedAt}">
      <student>
        <studentId><xsl:value-of select="a3:student/a3:studentId"/></studentId>
        <fullName><xsl:value-of select="concat(a3:student/a3:familyName, ' ', a3:student/a3:givenName)"/></fullName>
        <email><xsl:value-of select="a3:student/a3:email"/></email>
        <phone><xsl:value-of select="a3:student/a3:phone"/></phone>
      </student>
      <courses>
        <xsl:for-each select="a3:courses/a3:course">
          <course kind="{@kind}">
            <xsl:if test="@coreq">
              <xsl:attribute name="coreq"><xsl:value-of select="@coreq"/></xsl:attribute>
            </xsl:if>
            <courseCode><xsl:value-of select="a3:courseCode"/></courseCode>
            <courseName><xsl:value-of select="a3:courseName"/></courseName>
            <credits><xsl:value-of select="a3:credits"/></credits>
          </course>
        </xsl:for-each>
      </courses>
    </registration>
  </xsl:template>
</xsl:stylesheet>
