import { CommonModule } from '@angular/common';
import { Component, Input } from '@angular/core';

import { AiContent } from '../../core/models';

@Component({
  selector: 'app-ai-panel',
  standalone: true,
  imports: [CommonModule],
  template: `
    <div class="rounded-xl border border-card-border bg-ai-panel p-4">
      <div class="mb-2 flex items-center gap-2">
        <span class="rounded bg-primary-blue px-1.5 py-0.5 text-[10px] font-bold tracking-wide text-white">AI</span>
        @if (label) {
          <span class="text-xs font-medium text-slate-500">{{ label }}</span>
        }
      </div>
      @if (content.available) {
        <p class="text-sm leading-relaxed text-slate-800">{{ content.text }}</p>
        <ng-content></ng-content>
      } @else {
        <p class="text-sm font-medium text-slate-700">{{ unavailableTitle }}</p>
        @if (content.errorMessage) {
          <p class="mt-1 text-xs text-slate-500">{{ content.errorMessage }}</p>
        }
        <ng-content select="[unavailable]"></ng-content>
      }
    </div>
  `
})
export class AiPanelComponent {
  @Input({ required: true }) content!: AiContent;
  @Input() label = '';
  @Input() unavailableTitle = 'AI summary unavailable';
}
