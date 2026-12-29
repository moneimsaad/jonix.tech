/** The bundle: five concentric lines, outermost first. One geometry, reused everywhere. */
export const LINES = ['enterprise', 'web', 'desktop', 'dashboards', 'mobile'] as const;
export type LineId = (typeof LINES)[number];
export const lineColor = (id: LineId) => `var(--line-${id})`;

export interface Bend { baseY: number; stemX: number; radius: number; step: number; from: number; to: number;
  /** Optional: instead of leaving upwards, turn out through the screen edge at `x`, centred on height `y` */
  exit?: { x: number; y: number } }

/** Runs in from the start edge, turns through a quarter circle, leaves upwards. */
export const bendPath = (b: Bend, i: number) => {
  const y = b.baseY - i * b.step, x = b.stemX - i * b.step, r = b.radius - i * b.step;
  const out = b.exit && b.exit.x - x;
  const end = b.exit ? `V${b.exit.y}A${out} ${out} 0 0 1 ${b.exit.x} ${b.exit.y - out!}h400` : `V${b.to}`;
  return `M${b.from} ${y}H${b.stemX - b.radius}A${r} ${r} 0 0 0 ${x} ${b.baseY - b.radius}${end}`;
};
