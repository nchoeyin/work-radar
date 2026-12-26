import { CommonModule } from '@angular/common';
import { Component, Input } from '@angular/core';

import { SourceLink } from '../../core/models';

@Component({
  selector: 'app-source-links',
  standalone: true,
  imports: [CommonModule],
  template: `
    <span class="flex items-center gap-1.5">
      @for (link of links; track link.source) {
        <a
          [href]="link.url"
          target="_blank"
          rel="noopener"
          class="rounded border border-card-border bg-white px-1.5 py-0.5 text-[11px] font-medium text-slate-600 hover:border-primary-blue hover:text-primary-blue"
          [title]="'Open in ' + link.label"
        >
          {{ link.label }}
        </a>
      }
    </span>
  `
})
export class SourceLinksComponent {
  @Input() links: SourceLink[] = [];
}
