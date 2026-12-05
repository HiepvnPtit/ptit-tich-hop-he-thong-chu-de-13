<schema xmlns="http://purl.oclc.org/dsdl/schematron">
  <ns prefix="ac" uri="http://university.example/academic"/>
  <pattern id="registration">
    <rule context="ac:registration">
      <assert id="BR-05" test="count(ac:courses/ac:course[@kind='LAB']) &lt;= 2">Mỗi phiếu được đăng ký tối đa 2 môn LAB.</assert>
      <assert id="BR-01" test="sum(ac:courses/ac:course/ac:credits) &lt;= 24">Tổng tín chỉ của phiếu vượt 24.</assert>
      <assert id="BR-04" test="substring(@semester,1,4) = substring-before(normalize-space(@submittedAt),'-')">Năm nộp khác năm học kỳ.</assert>
    </rule>
    <rule context="ac:course">
      <let name="target" value="@coreq"/>
      <assert id="BR-02" test="(@kind='LAB' and @coreq) or (@kind='THEORY' and not(@coreq))">LAB cần coreq, THEORY phải bỏ coreq.</assert>
      <assert id="BR-03" test="not(@coreq) or ../ac:course[@kind='THEORY' and ac:courseCode=$target]">Môn đi kèm phải thuộc loại THEORY.</assert>
    </rule>
  </pattern>
</schema>
