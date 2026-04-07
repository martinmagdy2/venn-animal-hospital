import glob
import re
import os

html_files = glob.glob(r"f:\under processing\VENN\blog\*.html")

new_footer = """<footer class="footer">
  <div class="max-w">
    <div class="footer-grid">
      <!-- Brand -->
      <div class="footer-brand">
        <a href="../index.html" class="nav-logo">
          <img src="../images/logo.png" alt="VENN" class="main-logo-img">
        </a>
        <p>Premium veterinary care in Cairo, Egypt. Advanced diagnostics, gentle hands, and a promise to always treat your pet like family.</p>
        <div class="footer-socials">
          <a href="https://web.facebook.com/vennanimalhospital" target="_blank" aria-label="Facebook"><i class="fab fa-facebook-f"></i></a>
          <a href="https://www.instagram.com/vennanimalhospital" target="_blank" aria-label="Instagram"><i class="fab fa-instagram"></i></a>
        </div>
      </div>

      <!-- Quick Links -->
      <div class="footer-col">
        <h4>Quick Links</h4>
        <ul>
          <li><a href="../index.html#why">Why VENN</a></li>
          <li><a href="../index.html#services">Services</a></li>
          <li><a href="../index.html#team">Our Team</a></li>
          <li><a href="../index.html#reviews">Reviews</a></li>
          <li><a href="../index.html#faq">FAQ</a></li>
          <li><a href="index.html">Blog</a></li>
        </ul>
      </div>

      <!-- Services -->
      <div class="footer-col">
        <h4>Services</h4>
        <ul>
          <li><a href="../index.html#services">Emergency Care</a></li>
          <li><a href="../index.html#services">Vaccination</a></li>
          <li><a href="../index.html#services">Surgery</a></li>
          <li><a href="../index.html#services">Digital X-Ray</a></li>
          <li><a href="../index.html#services">Home Visits</a></li>
        </ul>
      </div>

      <!-- Contact -->
      <div class="footer-col">
        <h4>Contact Us</h4>
        <div class="footer-contact-line">
          <span class="fc-icon">📍</span>
          <a href="https://www.google.com/maps/search/?api=1&query=Venn+Animal+Hospital,+Cairo,+Egypt" target="_blank" class="footer-address-link">التجمع الخامس — الحي الأول — مول لايف ميديكال — خلف المحكمه, Cairo, Egypt</a>
        </div>
        <div class="footer-contact-line">
          <span class="fc-icon">📞</span>
          <a href="tel:+201080000657" style="color: var(--gold); font-weight:700;">01080000657</a>
        </div>
        <div class="footer-contact-line">
          <span class="fc-icon">💬</span>
          <a href="https://wa.me/201080000657" target="_blank">WhatsApp Us</a>
        </div>
      </div>
    </div>
    <div class="footer-bottom">
      © 2026 VENN Animal Hospital.
    </div>
  </div>
</footer>

<!-- ═══════ WHATSAPP FLOAT ═══════ -->
<a href="https://wa.me/201080000657?text=Hi%20VENN!%20I'd%20like%20to%20book%20an%20appointment." target="_blank" class="wa-float" id="waFloat" aria-label="WhatsApp">
  <i class="fab fa-whatsapp"></i>
</a>"""

for f in html_files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    pattern_footer = re.compile(r'<footer class="footer">.*?</footer>', re.DOTALL)
    
    if "<!-- ═══════ WHATSAPP FLOAT ═══════ -->" not in content:
        new_content = pattern_footer.sub(new_footer, content)
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        print(f"Updated {os.path.basename(f)}")
    else:
        print(f"Already updated {os.path.basename(f)}")
