import React from "react";
import { ChevronLeft, ChevronRight } from "lucide-react";

export function Footer({ back, next }) {
  return (
    <div className="footer">
      <button className="btn secondary" onClick={back}>
        <ChevronLeft size={16} /> Back
      </button>
      <button className="btn primary" onClick={next}>
        Next <ChevronRight size={16} />
      </button>
    </div>
  );
}

export default Footer;
