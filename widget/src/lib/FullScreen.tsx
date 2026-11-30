import { useEffect } from "react";
import { createPortal } from "react-dom";

/** Shows its children in place, or over the whole window while `open`.
 *  Esc closes it, and the page behind does not scroll while it is open. */
export function FullScreen({
  open,
  onClose,
  children,
}: {
  open: boolean;
  onClose: () => void;
  children: React.ReactNode;
}) {
  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
    };
    document.addEventListener("keydown", onKey);
    const overflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";
    return () => {
      document.removeEventListener("keydown", onKey);
      document.body.style.overflow = overflow;
    };
  }, [open, onClose]);

  if (!open) return <>{children}</>;
  // On the body, so no ancestor's transform or overflow can clip it.
  return createPortal(
    <div
      role="dialog"
      aria-modal="true"
      style={{
        position: "fixed",
        inset: 0,
        zIndex: 1300,
        overflow: "auto",
        padding: 20,
        background: "var(--background, #fff)",
        color: "var(--foreground, #111)",
        fontFamily: "inherit",
      }}
    >
      {children}
    </div>,
    document.body,
  );
}

export function FullScreenButton({ open, onToggle }: { open: boolean; onToggle: () => void }) {
  return (
    <button
      type="button"
      onClick={onToggle}
      title={open ? "Exit full screen (Esc)" : "Full screen"}
      style={{
        display: "inline-flex",
        alignItems: "center",
        gap: 6,
        padding: "5px 10px",
        fontSize: 12,
        fontWeight: 500,
        lineHeight: 1,
        color: "var(--foreground)",
        background: "var(--card)",
        border: "1px solid var(--border)",
        borderRadius: 8,
        cursor: "pointer",
      }}
    >
      <svg width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" strokeWidth="1.5" aria-hidden="true">
        {open ? (
          <path d="M4.5 1v3.5H1M7.5 1v3.5H11M4.5 11V7.5H1M7.5 11V7.5H11" />
        ) : (
          <path d="M1 4.5V1h3.5M11 4.5V1H7.5M1 7.5V11h3.5M11 7.5V11H7.5" />
        )}
      </svg>
      {open ? "Exit full screen" : "Full screen"}
    </button>
  );
}
