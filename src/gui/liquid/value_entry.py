from PySide6.QtCore import QRectF, QSize, Qt, Signal
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QHBoxLayout, QPushButton, QSizePolicy, QWidget

from src.gui.theme import ColorThemeManager, theme_pixmap


class GlassValueEntry(QWidget):
    """Read-only Liquid Glass value display with optional increase/decrease stepper.

    When ``step`` is provided, ``+``/``-`` buttons appear so the user can adjust
    the value inline without opening the value editor dialog — useful for
    fine-tuning Liquid Glass effect strengths (specular opacity, blur radius,
    etc.) directly from the tweaks menu.
    """

    valueChanged = Signal(str)

    def __init__(self, title, parent=None, step=None, min_val=None, max_val=None):
        super().__init__(parent)
        self.title = title
        self.value = 'Not set'
        self.step = step
        self.min_val = min_val
        self.max_val = max_val

        self.setProperty('liquidValueEntry', True)
        self.setMinimumWidth(0)
        self.setFixedHeight(36)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.setStyleSheet('background:transparent;border:none;')

        layout = QHBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        self.entry = QPushButton(self)
        self.entry.setProperty('liquidValueEntry', True)
        self.entry.setCursor(Qt.PointingHandCursor)
        self.entry.setStyleSheet('background:transparent;border:none;')
        self.entry.setFocusPolicy(Qt.NoFocus)
        layout.addWidget(self.entry, 1)

        self.btn_dec = None
        self.btn_inc = None
        if step is not None:
            self.btn_dec = self._make_stepper('−', self._decrease)
            self.btn_inc = self._make_stepper('+', self._increase)
            layout.addWidget(self.btn_dec)
            layout.addWidget(self.btn_inc)

        self.set_display_value(self.value)
        ColorThemeManager.instance().theme_changed.connect(self.update)

    def _make_stepper(self, text, handler):
        btn = QPushButton(text, self)
        btn.setFixedSize(32, 32)
        btn.setCursor(Qt.PointingHandCursor)
        btn.setFocusPolicy(Qt.NoFocus)
        btn.clicked.connect(handler)
        return btn

    def _current_number(self):
        try:
            return float(self.value)
        except (TypeError, ValueError):
            return None

    def _increase(self):
        cur = self._current_number()
        if cur is None or self.step is None:
            return
        val = cur + self.step
        if self.max_val is not None:
            val = min(val, self.max_val)
        self.set_value(val)

    def _decrease(self):
        cur = self._current_number()
        if cur is None or self.step is None:
            return
        val = cur - self.step
        if self.min_val is not None:
            val = max(val, self.min_val)
        self.set_value(val)

    def set_value(self, number):
        self.set_display_value(number)
        self.valueChanged.emit(str(number))

    def set_display_value(self, value):
        self.value = str(value)
        self.entry.setAccessibleName(f'{self.title}, editable value: {self.value}')
        self.entry.setToolTip(self.value)
        if self.btn_dec is not None:
            cur = self._current_number()
            disabled = cur is None
            if self.min_val is not None and cur is not None:
                disabled = disabled or cur <= self.min_val
            self.btn_dec.setEnabled(not disabled)
            if self.max_val is not None and cur is not None:
                disabled = disabled or cur >= self.max_val
            self.btn_inc.setEnabled(not disabled)
        self.entry.update()

    def sizeHint(self):
        return QSize(140, 36)

    def minimumSizeHint(self):
        return QSize(80, 36)

    def paintEvent(self, event):
        c = ColorThemeManager.instance().colors
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        p.setOpacity(1 if self.isEnabled() else .45)
        r = QRectF(self.rect()).adjusted(.5, .5, -.5, -.5)
        p.setPen(QPen(QColor(c.accent if self.hasFocus() else c.border), 1))
        p.setBrush(QColor(c.bg_tertiary))
        p.drawRoundedRect(r, 10, 10)
        icon = theme_pixmap(':/icon/edit-value.svg', c.text_secondary, 20, self.devicePixelRatioF())
        p.drawPixmap(QRectF(10, 8, 20, 20), icon, QRectF(icon.rect()))
        p.setFont(self.font())
        p.setPen(QColor(c.text_primary))
        text = self.fontMetrics().elidedText('Value: ' + self.value, Qt.ElideRight, max(0, self.width() - 110))
        p.drawText(QRectF(38, 0, max(0, self.width() - 48), self.height()), Qt.AlignVCenter, text)

    def setEnabled(self, enabled):
        super().setEnabled(enabled)
        self.entry.setEnabled(enabled)
        if self.btn_dec is not None:
            self.btn_dec.setEnabled(enabled and self.btn_dec.isEnabled())
        if self.btn_inc is not None:
            self.btn_inc.setEnabled(enabled and self.btn_inc.isEnabled())
