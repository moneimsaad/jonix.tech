/** The bundle: five concentric lines, outermost first. One geometry, reused everywhere. */
export const LINES = ['enterprise', 'web', 'desktop', 'dashboards', 'mobile'] as const;
export type LineId = (typeof LINES)[number];
export const lineColor = (id: LineId) => `var(--line-${id})`;

export interface Bend { baseY: number; stemX: number; radius: number; step: number; from: number; to: number }

/** Runs in from the start edge, turns through a quarter circle, leaves upwards. */
export const bendPath = (b: Bend, i: number) => {
  const y = b.baseY - i * b.step, x = b.stemX - i * b.step, r = b.radius - i * b.step;
  return `M${b.from} ${y}H${b.stemX - b.radius}A${r} ${r} 0 0 0 ${x} ${b.baseY - b.radius}V${b.to}`;
};
