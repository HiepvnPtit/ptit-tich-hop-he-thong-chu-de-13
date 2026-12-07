<schema xmlns="http://purl.oclc.org/dsdl/schematron">
  <ns prefix="f" uri="http://university.example/finance"/>
  <pattern id="invoice">
    <rule context="f:line">
      <assert id="FR-01" test="number(@amount) = @credits * @unitPrice">Tiền dòng phải bằng tín chỉ nhân đơn giá.</assert>
      <assert id="FR-02" test="number(@lineNo) = count(preceding-sibling::f:line) + 1">Số dòng phải liên tục từ 1.</assert>
    </rule>
    <rule context="f:summary">
      <let name="lines" value="../f:lineItems/f:line"/>
      <let name="theory" value="$lines[@kind='THEORY']"/>
      <let name="lab" value="$lines[@kind='LAB']"/>
      <let name="ts" value="f:subtotal[@kind='THEORY']"/>
      <let name="ls" value="f:subtotal[@kind='LAB']"/>
      <assert id="FR-03" test="
        boolean($theory) = boolean($ts) and boolean($lab) = boolean($ls)
        and (not($theory) or ($ts/@amount = sum($theory/@amount) and $ts/@credits = sum($theory/@credits)))
        and (not($lab) or ($ls/@amount = sum($lab/@amount) and $ls/@credits = sum($lab/@credits)))">Tổng phụ và các loại môn phải khớp với chi tiết.</assert>
      <assert id="FR-04" test="number(f:totalAmount) = sum($lines/@amount)">Tổng tiền sai.</assert>
      <assert id="FR-05" test="number(f:totalCredits) = sum($lines/@credits)">Tổng tín chỉ sai.</assert>
    </rule>
  </pattern>
</schema>
