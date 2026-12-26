import { CommonModule } from '@angular/common';
import { Component, Input } from '@angular/core';

import { Severity } from '../../core/models';

@Component({
  selector: 'app-severity-badge',
  standalone: true,
  imports: [CommonModule],
  template: `
    @if (blocked) {
      <span class="inline-flex items-center rounded-full bg-blocked-bg px-2.5 py-1 text-xs font-semibold text-blocked-fg">
        Blocked
      </span>
    } @else if (severity === 'critical') {
      <span class="inline-flex items-center rounded-full bg-critical-bg px-2.5 py-1 text-xs font-semibold text-critical-fg">
        Critical
      </span>
    } @else if (severity === 'high') {
      <span class="inline-flex items-center rounded-full bg-high-bg px-2.5 py-1 text-xs font-semibold text-high-fg">
        High
      </span>
    } @else if (severity === 'medium') {
      <span class="inline-flex items-center rounded-full bg-medium-bg px-2.5 py-1 text-xs font-semibold text-medium-fg">
        Medium
      </span>
    }
  `
})
export class SeverityBadgeComponent {
  @Input() severity: Severity | null = null;
  @Input() blocked = false;
}
