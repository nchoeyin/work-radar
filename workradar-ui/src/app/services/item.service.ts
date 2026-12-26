import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { API_BASE_URL } from '../core/config';
import { ItemDetail } from '../core/models';

@Injectable({ providedIn: 'root' })
export class ItemService {
  private http = inject(HttpClient);

  get(id: number): Observable<ItemDetail> {
    return this.http.get<ItemDetail>(`${API_BASE_URL}/items/${id}`);
  }
}
